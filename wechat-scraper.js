#!/usr/bin/env node

const { spawnSync } = require('child_process');
const path = require('path');

const target = path.join(process.env.HOME || '/root', '.openclaw', 'skills', 'wechat-reader', 'main.js');
const result = spawnSync(process.execPath, [target, ...process.argv.slice(2)], {
  stdio: 'inherit',
});

if (result.error) {
  console.error(`❌ 无法调用微信阅读技能: ${result.error.message}`);
  process.exit(1);
}

process.exit(result.status ?? 1);
