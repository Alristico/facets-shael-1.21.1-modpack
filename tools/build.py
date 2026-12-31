"""Run from the playable profile with Python 3.11+. Use --refresh after changing mods."""
from pathlib import Path
import argparse
import json
import hashlib
import shutil
import subprocess
import re
import sys
import zipfile

root = Path(__file__).resolve().parents[1]
parser = argparse.ArgumentParser(description=__doc__)
mode = parser.add_mutually_exclusive_group()
mode.add_argument('--refresh', action='store_true', help='Update mod pins from this CurseForge profile')
mode.add_argument('--from-manifest', action='store_true', help='Build from Git without installed JAR checks')
args = parser.parse_args()
manifest_path = root / 'manifest.json'
manifest = json.loads(manifest_path.read_text())
if manifest['minecraft']['version'] != '1.21.1' or manifest['overrides'] != 'overrides':
    raise ValueError('Unexpected Minecraft version or overrides path')
if not args.from_manifest:
    for kind in ('client', 'server', 'startup'):
        example = root / 'kubejs' / (kind + '_scripts') / 'main.js'
        if example.exists():
            lines = example.read_text(encoding='utf-8-sig').strip().splitlines()
            if lines != ['// Visit the wiki for more info - https://kubejs.com/',
                         f"console.info('Hello, World! (Loaded {kind} example script)')"]:
                raise ValueError(f'Move custom code from ignored {example.relative_to(root)} to a named script')
    profile = json.loads((root / 'minecraftinstance.json').read_text(encoding='utf-8-sig'))
    loader = profile['baseModLoader']
    addons = profile['installedAddons']
    jars = {p.name: p.stat().st_size for p in (root / 'mods').glob('*.jar')}
    pinned = {}
    for mod in addons:
        f = mod['installedFile']
        if (mod['categoryClassID'] != 6 or mod['exportDisabledReason'] or mod['isModified']
                or not mod['isEnabled'] or not f['isAvailable'] or not f['id'] or not mod['addonID']):
            raise ValueError('Review export metadata for ' + mod['name'])
        if jars.get(f['fileName']) != f['fileLength']:
            raise ValueError('Missing or changed file ' + f['fileName'])
        jar = root / 'mods' / f['fileName']
        expected = next(h['value'] for h in f['hashes'] if h['type'] == 1)
        with jar.open('rb') as stream:
            if hashlib.file_digest(stream, 'sha1').hexdigest() != expected.lower():
                raise ValueError('Changed mod ' + jar.name)
        pinned[mod['addonID']] = f['id']
    if len(pinned) != len(jars) or len(pinned) != len(addons):
        raise ValueError('Resolve duplicate or untracked mods first')

    if manifest['minecraft'] != {'version': loader['minecraftVersion'],
                                 'modLoaders': [{'id': loader['name'], 'primary': True}]}:
        raise ValueError('Review Minecraft and NeoForge versions')
    refs = [dict(projectID=k, fileID=v, required=True) for k,v in sorted(pinned.items())]
    if args.refresh:
        manifest['files'] = refs
        manifest_path.write_text(json.dumps(manifest, indent=2) + '\n')
    if manifest['files'] != refs:
        raise ValueError('Review installed mods before refreshing the manifest')

refs = manifest['files']
if not refs or len({r['projectID'] for r in refs}) != len(refs) or not all(
        r['projectID'] > 0 and r['fileID'] > 0 and r['required'] is True for r in refs):
    raise ValueError('Invalid mod pins')

# Read the same inclusion rules as Git, including new files before staging.
# Recheck tracked paths too, since adding an ignore rule doesn't untrack a file.
git = shutil.which('git') or 'git'
def git_paths(*args, data=None):
    result = subprocess.run([git, *args], cwd=root, input=data, stdout=subprocess.PIPE)
    if result.returncode and not (args[0] == 'check-ignore' and result.returncode == 1):
        raise RuntimeError('Cannot determine release files using Git')
    return set(result.stdout.decode('utf-8').split('\0')) - {''}

roots = ['config', 'defaultconfigs', 'kubejs', 'scripts', 'datapacks', 'moonlight-global-datapacks/shael-compat', 'resourcepacks/shael-client-fixes']
paths = git_paths('ls-files', '-z', '--cached', '--others', '--exclude-standard', '--', *roots)
ignored = git_paths('check-ignore', '--no-index', '-z', '--stdin',
                    data=('\0'.join(paths) + '\0').encode())
paths -= ignored
if not args.from_manifest:
    subprocess.run([sys.executable, '-B', 'tools/shael_ores.py'], cwd=root, check=True)
required = {'config/Mekanism/world.toml', 'config/runelic.json',
            'config/almostunified/startup.json', 'config/almostunified/duplicates.json',
            'config/almostunified/unification/materials.json',
            'kubejs/assets/animusnv/models/block/bloodwood_branch.json',
            'kubejs/assets/animusnv/models/block/stripped_bloodwood_branch.json',
            'resourcepacks/shael-client-fixes/assets/neovitae/sounds.json',
            'resourcepacks/shael-client-fixes/pack.mcmeta',
            'moonlight-global-datapacks/shael-compat/pack.mcmeta'}
required.update('moonlight-global-datapacks/shael-compat/data/' + p for p in (
    'everycomp/recipe/q/rats/pirat_from_quark_hedge_crop.json',
    'minecraft/tags/item/rabbit_food.json',
    'neovitae/data_maps/neovitae/imperfect_ritual/imperfect_ritual_stats.json',
    'rats/loot_table/gameplay/fishing/ratlantis.json',
    'shael/loot_table/crops/pirat_hedge.json',
    'siren_head/tags/worldgen/biome/has_structure/siren_pole_biomes.json'))
required.update('kubejs/data/' + p for p in json.loads((root / 'tools/shael_ore_files.json').read_text()))
if required - paths:
    raise ValueError(f'Missing required overrides: {required - paths}')
private = re.compile(
    rb'(?i)\b[a-z]:[\\/]+(?:users|games|documents and settings)[\\/]|/home/[^/]+/|'
    rb'saves[\\/]+(?!<world name>)[^/\\\r\n]+[\\/]+serverconfig|[\w.+-]+@[\w.-]+\.[a-z]{2,}|'
    rb'\b[a-f0-9]{8}-(?:[a-f0-9]{4}-){3}[a-f0-9]{12}\b|'
    rb'discord(?:app)?\.com/api/webhooks/|-----BEGIN [A-Z ]*PRIVATE KEY|'
    rb'(?:access[_-]?token|api[_-]?key|password|client[_-]?secret)["\x27 ]*[:=]\s*["\x27]?[a-z0-9_-]{5,}')
# The source profile has a unique server ID and client preferences in this file.
# Only the reviewed gameplay sections are safe for redistribution.
draconic = 'config/brandon3055/DraconicEvolution.cfg'
paths.add(draconic)
payload = {}
for name in sorted(paths):
    path = root / ('tools/DraconicEvolution.cfg' if name == draconic else name)
    if path.resolve() != path or not path.is_file():
        raise ValueError('Review deleted or linked file ' + name)
    data = path.read_bytes()
    if b'\x00' in data and not name.endswith(('.png', '.ogg', '.nbt')):
        raise ValueError('Review binary payload ' + name)
    if name == draconic and (b'serverID' in data or b'"Client" {' in data):
        raise ValueError('Remove local Draconic Evolution settings')
    if private.search(data.replace(b'/saves/myworld/serverconfig', b'') if name == 'config/constructionwand-server.toml' else data) or private.search(name.encode()):
        raise ValueError('Review potential private data in ' + name)
    if re.search(rb'allthemods staff|all the mods (?:9|10)|\batm(?:9|10)\b|allthemods:', data, re.I):
        raise ValueError('Review provenance of ' + name)
    if name.endswith(('.json', '.mcmeta')):
        # Some Forge mods use whole-line comments in otherwise standard JSON.
        source = data.decode('utf-8-sig')
        if name.startswith('config/'):
            source = re.sub(r'(?m)^[ \t]*//.*$', '', source)
        try:
            json.loads(source)
        except ValueError as exc:
            raise ValueError('Invalid JSON in ' + name) from exc
    payload['overrides/' + name] = data if b'\x00' in data else data.replace(b'\r\n', b'\n')
options = (root / 'tools/options.txt').read_text().splitlines()
if options != ['version:3955', 'resourcePacks:["vanilla","mod_resources","file/shael-client-fixes"]']:
    raise ValueError('Review pack defaults')
payload['overrides/options.txt'] = ('\n'.join(options) + '\n').encode()
payload['manifest.json'] = manifest_path.read_bytes().replace(b'\r\n', b'\n')
folder = root / 'releases'
folder.mkdir(exist_ok=True)
version = manifest['version']
if not re.fullmatch(r'\d+\.\d+\.\d+', version):
    raise ValueError('Expected numeric release version')
archive = folder / f"Shael-{manifest['minecraft']['version']}-{version}.zip"
temp = archive.with_suffix('.zip.tmp')
with zipfile.ZipFile(temp, 'w') as out:
    for name,data in sorted(payload.items()):
        out.writestr(zipfile.ZipInfo(name), data, compress_type=zipfile.ZIP_DEFLATED)
with zipfile.ZipFile(temp) as check:
    if check.testzip() or set(check.namelist()) != set(payload):
        raise ValueError('Archive verification failed')
temp.replace(archive)
print(archive, len(refs), 'mods,', len(payload)-1, 'overrides')
