// Ad-hoc signature for the Apple Silicon / Intel Mac copies (no Apple account).
// Without it the Apple Silicon copy says «damaged» on M1/M2/M3 (an Apple Silicon Mac needs every app to be signed).
// Used only by the second Mac build in release.yml (-c.afterPack); the universal copy is made as before.
const { execFileSync } = require('child_process');
const path = require('path');
exports.default = async function (context) {
  if (context.electronPlatformName !== 'darwin') return;
  const app = path.join(context.appOutDir, context.packager.appInfo.productFilename + '.app');
  execFileSync('codesign', ['--force', '--deep', '--sign', '-', app], { stdio: 'inherit' });
  execFileSync('codesign', ['--verify', '--deep', '--strict', '--verbose=2', app], { stdio: 'inherit' });
};
