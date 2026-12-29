// Granite & Frost — entry point for the make.fun bounty
// "Make the best curling game" (best-curling-game-20261228-2125).
// Node 22+, standard library only. Stages game/ + screenshots/ into the
// output directory and writes dossier.json via vendor/makefun-game.ts
// (official kit library, unchanged).
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
import { cpSync, existsSync, mkdirSync, readFileSync, readdirSync, statSync, writeFileSync } from 'node:fs';
import { join } from 'node:path';
import { fileURLToPath } from 'node:url';
import { buildDossier, DossierError, type DossierCaps } from './vendor/makefun-game.ts';

const repoDir = fileURLToPath(new URL('.', import.meta.url));
const outputDir = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';

function fail(message: string): never { console.error(message); process.exit(1); }

function checkGameIsOffline(): string {
  const indexPath = join(repoDir, 'game', 'index.html');
  if (!existsSync(indexPath)) fail('Missing game/index.html — bundle incomplete.');
  const markup = readFileSync(indexPath, 'utf8');
  if (/https?:\/\//.test(markup) || /<script[^>]+src=/.test(markup) || /<link[^>]+href=/.test(markup)) {
    fail('game/index.html must be fully offline: external reference found.');
  }
  return indexPath;
}

function stageBundle(): void {
  mkdirSync(outputDir, { recursive: true });
  cpSync(join(repoDir, 'game'), join(outputDir, 'game'), { recursive: true });
  const stagedShots = join(outputDir, 'screenshots');
  mkdirSync(stagedShots, { recursive: true });
  const sourceShots = join(repoDir, 'screenshots');
  if (existsSync(sourceShots)) cpSync(sourceShots, stagedShots, { recursive: true });
}

const CAPS: DossierCaps = {
  text_max_bytes: 163840,
  screenshots: { max: 4, max_bytes: 262144 },
  game_max_files: 993,
  game_max_bytes: 50331648,
  game_path_max_bytes: 1000,
};

function main(): void {
  const indexPath = checkGameIsOffline();
  stageBundle();
  const dossierPath = join(outputDir, 'dossier.json');
  try {
    writeFileSync(dossierPath, buildDossier(outputDir, CAPS));
  } catch (err) {
    if (!(err instanceof DossierError)) throw err;
    fail(`main.ts: no dossier.json written: ${err.message}`);
  }
  const shotNames = readdirSync(join(outputDir, 'screenshots')).sort();
  console.log('Granite & Frost: bundle OK');
  console.log(`  game/index.html : ${statSync(indexPath).size} bytes, fully offline`);
  console.log(`  screenshots     : ${shotNames.join(', ')}`);
  console.log(`  dossier.json    : ${statSync(dossierPath).size} bytes`);
}

main();
