"""Does the match-data service still look the way the app expects? Run once a day; a failure means the app needs an update.
Needs: pip install duckdb"""
import json, sys, time, urllib.request
import duckdb

BASE = 'https://data.deadlock-api.com/v2/manifest.json'
COLS = '''match_id account_id hero_id team won player_slot assigned_lane start_time duration_s match_mode game_mode average_badge
average_badge_team0 average_badge_team1 net_worth kills deaths assists last_hits denies player_level abandon_match_time_s hero_build_id
created_at items.item_id items.game_time_s items.sold_time_s items.imbued_ability_id items.upgrade_id items.flags stats.time_stamp_s
stats.net_worth stats.player_damage stats.player_damage_taken stats.player_healing stats.self_healing stats.weapon_power stats.tech_power
stats.kills stats.deaths stats.level stats.bullet_kills stats.ability_kills stats.melee_kills stats.shots_hit stats.shots_missed
stats.hero_bullets_hit stats.hero_bullets_hit_crit stats.damage_mitigated stats.max_health'''.split()
bad = []


def get(u):
    r = urllib.request.Request(u, headers={'User-Agent': 'ProjectEternus-check/1'})
    for i in range(3):
        try: return urllib.request.urlopen(r, timeout=90).read()
        except Exception as e:
            err = e; time.sleep(20)
    raise err


def step(name, fn):
    try: print('OK  ', name, fn() or '')
    except Exception as e: bad.append(name); print('FAIL', name, repr(e)[:300])


m = {}


def manifest():
    m.update(json.loads(get(BASE))); t = m['tables']['match_player']
    have = {c['name'] for c in t['columns']}; lost = [c for c in COLS if c not in have]
    assert not lost, f'columns gone: {lost}'
    age = (time.time() - t['watermark_hi']) / 3600; assert age < 48, f'newest data is {age:.0f} hours old'
    return f"format {m.get('format')}, {len(t['files'])} files, newest data {age:.1f} hours old"


def read_file():
    t = m['tables']['match_player']; f = min((f for f in t['files'] if f['kind'] == 'delta' and f['rows'] > 1000), key=lambda f: f['bytes'])
    assert f['key'].endswith('.vortex'), 'file type changed: ' + f['key']
    c = duckdb.connect(); c.execute('INSTALL httpfs; INSTALL vortex; LOAD httpfs; LOAD vortex')
    q = ', '.join(f'"{x}"' for x in COLS)
    n, a, b = c.execute(f"""SELECT count(*), count(*) FILTER (CAST(game_mode AS VARCHAR) = 'Normal'), count(*) FILTER (CAST(match_mode AS VARCHAR) IN ('Unranked','Ranked'))
        FROM (SELECT {q} FROM read_vortex('{m['public_url']}/{f['key']}'))""").fetchone()
    assert n and a and b, f'rows {n}, normal {a}, ranked or unranked {b}'
    return f'{n} rows read'


def api(path, least):
    d = json.loads(get('https://api.deadlock-api.com' + path)); assert len(d) >= least, f'only {len(d)} entries'; return f'{len(d)} entries'


step('match file list', manifest)
if m: step('reading a match file', read_file)
step('items', lambda: api('/v1/assets/items', 100))
step('heroes', lambda: api('/v1/assets/heroes', 30))
step('patch notes', lambda: api('/v2/patches', 5))
sys.exit(('Needs attention: ' + ', '.join(bad)) if bad else 0)
