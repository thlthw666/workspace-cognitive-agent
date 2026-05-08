import json
import math
import os
import re
import statistics
from collections import Counter, defaultdict
from datetime import datetime
from io import StringIO, BytesIO

import pandas as pd
import requests
from bs4 import BeautifulSoup
from pypdf import PdfReader

BASE = os.path.dirname(__file__)
HEADERS = {
    'User-Agent': 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0 Safari/537.36',
    'Referer': 'https://fundf10.eastmoney.com/jbgk_511380.html'
}

session = requests.Session()
session.headers.update(HEADERS)


def get(url, **kwargs):
    r = session.get(url, timeout=30, **kwargs)
    r.raise_for_status()
    return r


def clean_text(x):
    if x is None:
        return None
    x = str(x)
    x = x.replace('\xa0', ' ')
    x = re.sub(r'\s+', ' ', x).strip()
    return x


def parse_jsonp(text):
    text = text.strip()
    if '(' in text and text.endswith(')'):
        text = text[text.find('(') + 1:-1]
    return json.loads(text)


def html_tables_from_fragment(fragment):
    return pd.read_html(StringIO(fragment))


def df_to_records(df):
    df = df.copy()
    df.columns = [clean_text(c) for c in df.columns]
    return [{clean_text(k): clean_text(v) for k, v in row.items()} for row in df.to_dict(orient='records')]


def save_json(path, data):
    with open(path, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)


def save_text(path, text):
    with open(path, 'w', encoding='utf-8') as f:
        f.write(text)


def fetch_basic_info():
    url = 'https://fundf10.eastmoney.com/jbgk_511380.html'
    tables = pd.read_html(url)
    basic_df = tables[1]
    basic = {}
    for _, row in basic_df.iterrows():
        basic[clean_text(row[0])] = clean_text(row[1])
        basic[clean_text(row[2])] = clean_text(row[3])

    html = get(url).text
    soup = BeautifulSoup(html, 'html.parser')
    sections = {}
    for label in ['投资目标', '投资理念', '投资范围', '投资策略', '分红政策', '风险收益特征']:
        node = soup.find(string=re.compile(label))
        if node:
            h4 = node.parent.parent if node.parent else None
            if h4:
                box = h4.find_parent('div', class_='boxitem')
                if box:
                    p = box.find('p')
                    if p:
                        sections[label] = clean_text(p.get_text(' ', strip=True))
    return {'table': basic, 'sections': sections, 'url': url}


def fetch_main_page_tables():
    url = 'https://fund.eastmoney.com/511380.html'
    tables = pd.read_html(url)
    out = {'url': url}
    mapping = {
        'overview': 2,
        'top_bonds': 6,
        'recent_nav': 7,
        'split_history': 8,
        'ratings': 9,
        'stage_returns': 10,
        'quarter_returns': 11,
        'year_returns': 12,
        'turnover_rates': 13,
        'manager_history': 14,
    }
    for name, idx in mapping.items():
        out[name] = df_to_records(tables[idx])
    return out


def extract_js_content(text):
    m = re.search(r'content:"(.*?)"(?:,|\})', text, flags=re.S)
    if not m:
        raise ValueError('content field not found')
    content = m.group(1)
    content = content.replace('\\"', '"').replace("\\'", "'").replace('\\/', '/')
    return content


def fetch_asset_alloc_scale_holders():
    zcpz_tables = pd.read_html(StringIO(get('https://fundf10.eastmoney.com/zcpz_511380.html').text))
    zcpz = zcpz_tables[1]
    gmbd_text = get('https://fundf10.eastmoney.com/FundArchivesDatas.aspx?type=gmbd&code=511380').text
    cyrjg_text = get('https://fundf10.eastmoney.com/FundArchivesDatas.aspx?type=cyrjg&code=511380').text
    gmbd_html = extract_js_content(gmbd_text)
    cyrjg_html = extract_js_content(cyrjg_text)
    gmbd_df = html_tables_from_fragment(gmbd_html)[0]
    cyrjg_df = html_tables_from_fragment(cyrjg_html)[0]
    return {
        'asset_allocation': df_to_records(zcpz),
        'scale_change': df_to_records(gmbd_df),
        'holder_structure': df_to_records(cyrjg_df),
        'source_urls': {
            'zcpz': 'https://fundf10.eastmoney.com/zcpz_511380.html',
            'gmbd': 'https://fundf10.eastmoney.com/FundArchivesDatas.aspx?type=gmbd&code=511380',
            'cyrjg': 'https://fundf10.eastmoney.com/FundArchivesDatas.aspx?type=cyrjg&code=511380',
        }
    }


def fetch_bond_holdings():
    txt = get('https://fundf10.eastmoney.com/FundArchivesDatas.aspx?type=zqcc&code=511380&year=&month=').text
    html = extract_js_content(txt)
    soup = BeautifulSoup(html, 'html.parser')
    tables = []
    for box in soup.select('div.box'):
        label = clean_text(box.select_one('h4 .left').get_text(' ', strip=True)) if box.select_one('h4 .left') else None
        date = None
        right = box.select_one('h4 .right')
        if right:
            date = clean_text(right.get_text(' ', strip=True))
        tbl = box.find('table')
        if tbl is not None:
            dfs = pd.read_html(StringIO(str(tbl)))
            if dfs:
                tables.append({
                    'label': label,
                    'date_label': date,
                    'rows': df_to_records(dfs[0])
                })
    latest = tables[0] if tables else None
    return {
        'quarters': tables,
        'latest_top10': latest,
        'source_url': 'https://fundf10.eastmoney.com/FundArchivesDatas.aspx?type=zqcc&code=511380&year=&month='
    }


def fetch_announcements():
    type_map = {
        0: '全部公告', 1: '发行运作', 2: '分红送配', 3: '定期报告', 4: '人事调整', 5: '基金销售', 6: '其他公告'
    }
    all_data = {}
    flat = []
    for t, name in type_map.items():
        page = 1
        page_size = 100
        items = []
        total = None
        while True:
            url = f'https://api.fund.eastmoney.com/f10/JJGG?callback=jQuery&fundcode=511380&pageindex={page}&pagesize={page_size}&type={t}'
            data = parse_jsonp(get(url).text)
            batch = data.get('Data', [])
            total = data.get('TotalCount', len(batch))
            items.extend(batch)
            if len(items) >= total or not batch:
                break
            page += 1
        all_data[name] = {'type': t, 'total': total, 'items': items}
        flat.extend(items)
    # unique by ID
    uniq = {}
    for item in flat:
        uniq[item['ID']] = item
    flat = sorted(uniq.values(), key=lambda x: x['PUBLISHDATE'], reverse=True)
    yearly_counts = defaultdict(lambda: Counter())
    for item in flat:
        year = item['PUBLISHDATEDesc'][:4]
        yearly_counts[year][type_map[int(item['NEWCATEGORY'])]] += 1
    key_keywords = ['基金合同', '招募说明书', '产品资料概要', '上市交易公告书', '折算结果', '季度报告', '年度报告', '中期报告', '基金经理变更']
    key_docs = []
    for kw in key_keywords:
        matched = [x for x in flat if kw in x['TITLE']]
        if matched:
            key_docs.append(matched[0])
    # plus earliest and latest launch doc
    type1 = all_data['发行运作']['items']
    if type1:
        by_date = sorted(type1, key=lambda x: x['PUBLISHDATE'])
        key_docs.extend([by_date[0], by_date[-1]])
    dedup = {}
    for item in key_docs:
        dedup[item['ID']] = item
    key_docs = list(dedup.values())
    for item in key_docs:
        item['pdf_url'] = f"http://pdf.dfcfw.com/pdf/H2_{item['ID']}_1.pdf"
        item['notice_url'] = f"http://fund.eastmoney.com/gonggao/{item['FUNDCODE']},{item['ID']}.html"
    return {
        'categories': all_data,
        'all_items': flat,
        'yearly_counts': {y: dict(c) for y, c in yearly_counts.items()},
        'key_docs': sorted(key_docs, key=lambda x: x['PUBLISHDATE'])
    }


def fetch_and_extract_pdfs(key_docs):
    pdf_dir = os.path.join(BASE, 'pdfs')
    os.makedirs(pdf_dir, exist_ok=True)
    extracted = []
    for item in key_docs:
        url = item['pdf_url']
        fn = f"{item['PUBLISHDATEDesc']}_{re.sub(r'[^0-9A-Za-z一-龥]+','_',item['TITLE'])[:80]}.pdf"
        path = os.path.join(pdf_dir, fn)
        try:
            pdf_bytes = get(url).content
            with open(path, 'wb') as f:
                f.write(pdf_bytes)
            reader = PdfReader(BytesIO(pdf_bytes))
            texts = []
            max_pages = min(20, len(reader.pages))
            for i in range(max_pages):
                try:
                    texts.append(reader.pages[i].extract_text() or '')
                except Exception:
                    texts.append('')
            text = '\n'.join(texts)
            txt_path = path + '.txt'
            save_text(txt_path, text)
            extracted.append({
                'title': item['TITLE'],
                'date': item['PUBLISHDATEDesc'],
                'pdf_path': path,
                'text_path': txt_path,
                'pdf_url': url,
                'excerpt': clean_text(text[:5000])
            })
        except Exception as e:
            extracted.append({
                'title': item['TITLE'],
                'date': item['PUBLISHDATEDesc'],
                'pdf_path': path,
                'pdf_url': url,
                'error': str(e)
            })
    return extracted


def fetch_quote_and_klines():
    quote_url = 'https://push2.eastmoney.com/api/qt/stock/get?secid=1.511380&fields=f43,f44,f45,f46,f47,f48,f57,f58,f59,f60,f86,f92,f116,f117,f168,f169,f170,f171,f177,f184'
    quote = get(quote_url).json()['data']
    kline_url = 'https://push2his.eastmoney.com/api/qt/stock/kline/get?secid=1.511380&klt=101&fqt=1&beg=20200101&end=20500101&fields1=f1,f2,f3,f4,f5,f6&fields2=f51,f52,f53,f54,f55,f56,f57,f58,f59,f60,f61'
    klines = get(kline_url).json()['data']['klines']
    rows = []
    for line in klines:
        d, o, c, h, l, v, amt, amp, pct, chg, turn = line.split(',')
        rows.append({
            'date': d, 'open': float(o), 'close': float(c), 'high': float(h), 'low': float(l),
            'volume': int(v), 'amount': float(amt), 'amp_pct': float(amp), 'pct_chg': float(pct),
            'chg': float(chg), 'turnover_pct': float(turn)
        })
    df = pd.DataFrame(rows)
    df['date'] = pd.to_datetime(df['date'])
    df['ret'] = df['close'].pct_change()
    df['cummax'] = df['close'].cummax()
    df['drawdown'] = df['close'] / df['cummax'] - 1
    latest = df.iloc[-1]
    first = df.iloc[0]
    years = max((latest['date'] - first['date']).days / 365.25, 0.01)
    cagr = (latest['close'] / first['close']) ** (1 / years) - 1
    ann_vol = float(df['ret'].std() * math.sqrt(244)) if len(df) > 2 else None
    max_dd = float(df['drawdown'].min()) if len(df) > 2 else None
    def period_return(n):
        if len(df) <= n:
            return None
        return float(df['close'].iloc[-1] / df['close'].iloc[-n-1] - 1)
    tech = {
        'since_inception_cagr': cagr,
        'annualized_vol': ann_vol,
        'max_drawdown': max_dd,
        'return_20d': period_return(20),
        'return_60d': period_return(60),
        'return_120d': period_return(120),
        'return_250d': period_return(250),
        'high_250d': float(df['high'].tail(250).max()),
        'low_250d': float(df['low'].tail(250).min()),
        'avg_turnover_20d': float(df['turnover_pct'].tail(20).mean()),
        'avg_amount_20d': float(df['amount'].tail(20).mean()),
        'latest_close': float(latest['close']),
        'latest_date': latest['date'].strftime('%Y-%m-%d'),
    }
    return {'quote': quote, 'kline_rows': rows, 'technical_stats': tech}


def fetch_intraday_microstructure():
    trends_url = 'https://push2his.eastmoney.com/api/qt/stock/trends2/get?secid=1.511380&ndays=5&iscr=0&fields1=f1,f2,f3,f4,f5,f6,f7,f8&fields2=f51,f52,f53,f54,f55,f56,f57,f58'
    details_url = 'https://push2.eastmoney.com/api/qt/stock/details/get?secid=1.511380&pos=0&fields1=f1,f2,f3,f4&fields2=f51,f52,f53,f54,f55'
    trends = get(trends_url).json()['data']['trends']
    details = get(details_url).json()['data']['details']

    minute_rows = []
    for x in trends:
        dt, _, close, high, low, vol, amt, avg = x.split(',')
        minute_rows.append({
            'datetime': dt, 'close': float(close), 'high': float(high), 'low': float(low),
            'volume': int(vol), 'amount': float(amt), 'avg_price': float(avg)
        })
    md = pd.DataFrame(minute_rows)
    md['datetime'] = pd.to_datetime(md['datetime'])
    latest_day = md['datetime'].dt.date.max()
    mdd = md[md['datetime'].dt.date == latest_day].copy()

    tick_rows = []
    for x in details:
        t, price, volume, count, side = x.split(',')
        tick_rows.append({
            'time': t, 'price': float(price), 'volume': int(volume), 'count': int(count), 'side': int(side)
        })
    td = pd.DataFrame(tick_rows)
    # side guess: 1 sell, 2 buy, 4 auction/neutral, 0 unknown
    buy_vol = int(td.loc[td['side'] == 2, 'volume'].sum())
    sell_vol = int(td.loc[td['side'] == 1, 'volume'].sum())
    neutral_vol = int(td.loc[td['side'].isin([0, 4]), 'volume'].sum())
    total_vol = int(td['volume'].sum())
    large_trade_cut = int(td['volume'].quantile(0.95)) if len(td) else 0
    large_trade_count = int((td['volume'] >= large_trade_cut).sum()) if large_trade_cut else 0
    vwap = float((td['price'] * td['volume']).sum() / max(td['volume'].sum(), 1)) if len(td) else None
    intraday = {
        'latest_day': str(latest_day),
        'minute_bars_count': int(len(mdd)),
        'day_high': float(mdd['high'].max()) if len(mdd) else None,
        'day_low': float(mdd['low'].min()) if len(mdd) else None,
        'day_close': float(mdd['close'].iloc[-1]) if len(mdd) else None,
        'day_vwap_from_minute': float(mdd['amount'].sum() / max(mdd['volume'].sum() * 100, 1)) if len(mdd) else None,
        'tick_count': int(len(td)),
        'tick_vwap': vwap,
        'buy_vol': buy_vol,
        'sell_vol': sell_vol,
        'neutral_or_auction_vol': neutral_vol,
        'net_buy_minus_sell': buy_vol - sell_vol,
        'buy_sell_ratio': float(buy_vol / sell_vol) if sell_vol else None,
        'large_trade_cut_volume': large_trade_cut,
        'large_trade_count': large_trade_count,
        'top10_ticks_by_volume': td.sort_values('volume', ascending=False).head(10).to_dict(orient='records'),
        'last50_ticks': td.tail(50).to_dict(orient='records'),
    }
    return {'minute_rows': minute_rows, 'intraday_stats': intraday}


def build_sources_md(data):
    lines = []
    lines.append('# 511380 研究来源清单\n')
    lines.append('## 一、基金/F10/行情基础页')
    lines.append('- 东方财富 F10 基本概况：https://fundf10.eastmoney.com/jbgk_511380.html')
    lines.append('- 天天基金主页面：https://fund.eastmoney.com/511380.html')
    lines.append('- 东方财富行情页：https://quote.eastmoney.com/sh511380.html')
    lines.append('')
    lines.append('## 二、结构化接口')
    lines.append('- 债券持仓明细：https://fundf10.eastmoney.com/FundArchivesDatas.aspx?type=zqcc&code=511380&year=&month=')
    lines.append('- 规模变动：https://fundf10.eastmoney.com/FundArchivesDatas.aspx?type=gmbd&code=511380')
    lines.append('- 持有人结构：https://fundf10.eastmoney.com/FundArchivesDatas.aspx?type=cyrjg&code=511380')
    lines.append('- 公告接口：https://api.fund.eastmoney.com/f10/JJGG?callback=jQuery&fundcode=511380&pageindex=1&pagesize=20&type=0')
    lines.append('- 实时行情：https://push2.eastmoney.com/api/qt/stock/get?secid=1.511380&fields=...')
    lines.append('- 日K线：https://push2his.eastmoney.com/api/qt/stock/kline/get?secid=1.511380&klt=101&fqt=1&beg=20200101&end=20500101&fields1=...&fields2=...')
    lines.append('- 分时趋势：https://push2his.eastmoney.com/api/qt/stock/trends2/get?secid=1.511380&ndays=5&iscr=0&fields1=...&fields2=...')
    lines.append('- 成交明细：https://push2.eastmoney.com/api/qt/stock/details/get?secid=1.511380&pos=0&fields1=...&fields2=...')
    lines.append('')
    lines.append('## 三、关键公告/PDF')
    for item in data['announcements']['key_docs']:
        lines.append(f"- {item['PUBLISHDATEDesc']}｜{item['TITLE']}｜{item['pdf_url']}")
    lines.append('')
    lines.append('## 四、公告统计')
    for cat, obj in data['announcements']['categories'].items():
        lines.append(f"- {cat}：{obj['total']} 条")
    return '\n'.join(lines)


def main():
    os.makedirs(BASE, exist_ok=True)
    data = {}
    data['basic_info'] = fetch_basic_info()
    data['main_page'] = fetch_main_page_tables()
    data['alloc_scale_holders'] = fetch_asset_alloc_scale_holders()
    data['bond_holdings'] = fetch_bond_holdings()
    data['announcements'] = fetch_announcements()
    data['pdf_extracts'] = fetch_and_extract_pdfs(data['announcements']['key_docs'])
    data['market'] = fetch_quote_and_klines()
    data['microstructure'] = fetch_intraday_microstructure()

    save_json(os.path.join(BASE, '511380_data.json'), data)
    save_text(os.path.join(BASE, '511380_sources.md'), build_sources_md(data))

    snapshot = {
        'name': data['basic_info']['table'].get('基金简称'),
        'full_name': data['basic_info']['table'].get('基金全称'),
        'code': data['basic_info']['table'].get('基金代码'),
        'fund_type': data['basic_info']['table'].get('基金类型'),
        'manager': data['basic_info']['table'].get('基金管理人'),
        'custodian': data['basic_info']['table'].get('基金托管人'),
        'inception': data['basic_info']['table'].get('成立日期/规模'),
        'latest_assets': data['basic_info']['table'].get('净资产规模'),
        'latest_shares': data['basic_info']['table'].get('份额规模'),
        'announcement_total': data['announcements']['categories']['全部公告']['total'],
        'latest_top_bond': data['bond_holdings']['latest_top10']['rows'][0] if data['bond_holdings']['latest_top10'] else None,
        'tech': data['market']['technical_stats'],
        'intraday': data['microstructure']['intraday_stats'],
    }
    save_json(os.path.join(BASE, '511380_snapshot.json'), snapshot)
    print(json.dumps(snapshot, ensure_ascii=False, indent=2))


if __name__ == '__main__':
    main()
