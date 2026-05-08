#!/usr/bin/env python3
import subprocess
import sys
import json

def run(cmd):
    try:
        result = subprocess.run(cmd, shell=True, capture_output=True, text=True, check=True)
        return result.stdout.strip()
    except subprocess.CalledProcessError as e:
        print(f"Error executing: {cmd}\n{e.stderr}")
        return None

def switch_model(target_model, provider="xiaoro"):
    print(f"[*] 准备切换模型至: {provider}/{target_model}")
    
    # 1. 设置主模型 (修正语法为: openclaw models set <model>)
    run(f"openclaw models set {provider}/{target_model}")
    
    # 2. 强制重启网关以清理缓存
    print("[*] 重启网关以应用配置...")
    run("openclaw gateway restart")
    
    # 3. 等待网关拉起
    import time
    print("[*] 等待 5 秒以确保网关拉起...")
    time.sleep(5)

    status = run("openclaw models status")
    print("\n[Audit] 当前模型状态:")
    print(status)
    
    # 4. 简易联通探针 (修改端口为 18791)
    print("\n[*] 执行模型联通性测试...")
    probe = run(f"curl -X POST -H 'Content-Type: application/json' -d '{{\"model\": \"{provider}/{target_model}\", \"prompt\": \"test\"}}' http://localhost:18791/v1/chat/completions")
    if probe:
        print("[+] 探针成功")
    else:
        print("[-] 探针失败")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python3 model_switch.py <model_name>")
        sys.exit(1)
        
    target = sys.argv[1]
    switch_model(target)
