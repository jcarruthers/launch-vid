// Finds playwright-core and a Chromium-based browser that are already on this computer. Downloads nothing.
const fs=require('fs'),path=require('path'),os=require('os');
exports.browser=async(near=[])=>{let pw;const tries=[process.env.PLAYWRIGHT_CORE,'playwright-core','playwright',...[process.cwd(),...near].filter(Boolean).flatMap(d=>['playwright-core','playwright'].map(m=>path.join(d,'node_modules',m)))].filter(Boolean);
 for(const m of tries)try{pw=require(m);break}catch{}
 if(!pw)throw Error('playwright-core was not found. Ask the person before installing it (npm i playwright-core), or set PLAYWRIGHT_CORE to a copy on this computer.');
 const C=os.homedir()+'/Library/Caches/ms-playwright',exe=[process.env.CHROME,...(fs.existsSync(C)?fs.readdirSync(C).filter(x=>/^chromium-/.test(x)).sort().reverse().flatMap(d=>['/chrome-mac-arm64/Google Chrome for Testing.app/Contents/MacOS/Google Chrome for Testing','/chrome-mac-x64/Google Chrome for Testing.app/Contents/MacOS/Google Chrome for Testing','/chrome-mac/Chromium.app/Contents/MacOS/Chromium'].map(x=>C+'/'+d+x)):[]),'/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'].filter(Boolean).find(fs.existsSync);
 return pw.chromium.launch(exe?{executablePath:exe}:{})};
