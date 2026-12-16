import {defineConfig} from 'vite';
export default defineConfig(({mode})=>({base:mode==='desktop'?'./':'/studio-next/dist/',build:{outDir:mode==='desktop'?'dist-desktop':'dist',target:'es2022',sourcemap:false,assetsInlineLimit:0},worker:{format:'es'}}));
