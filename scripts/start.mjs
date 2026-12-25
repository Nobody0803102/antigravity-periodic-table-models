// 零外部依赖 ESM 启动器：按优先级查找 Python 并透传 stdio 至 global_mcp.py
import { spawn } from 'node:child_process';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';

const scriptDir = dirname(fileURLToPath(import.meta.url));
const pyScript = join(scriptDir, 'global_mcp.py');

const candidates = [
  { cmd: 'python', args: ['-B', '-X', 'utf8', pyScript] },
  { cmd: 'py', args: ['-3', '-B', '-X', 'utf8', pyScript] },
  { cmd: 'python3', args: ['-B', '-X', 'utf8', pyScript] },
];

let child = null;

function forwardSignal(sig) {
  if (child && !child.killed) {
    try { child.kill(sig); } catch {}
  }
}

process.on('SIGINT', () => forwardSignal('SIGINT'));
process.on('SIGTERM', () => forwardSignal('SIGTERM'));

function tryLaunch(index) {
  if (index >= candidates.length) {
    process.stderr.write('[periodic-table-models] 未找到可用的 Python 3 运行时。\n');
    process.exit(1);
    return;
  }
  const { cmd, args } = candidates[index];
  const proc = spawn(cmd, args, {
    stdio: 'inherit',
    windowsHide: true,
    env: process.env,
  });
  child = proc;

  let retried = false;
  proc.on('error', (err) => {
    if (err && err.code === 'ENOENT' && !retried) {
      retried = true;
      tryLaunch(index + 1);
      return;
    }
    process.stderr.write(`[periodic-table-models] 启动失败 (${cmd}): ${err?.message || err}\n`);
    process.exit(1);
  });

  proc.on('exit', (code, signal) => {
    if (retried) return;
    if (signal) {
      process.kill(process.pid, signal);
      return;
    }
    process.exit(code ?? 0);
  });
}

tryLaunch(0);
