"""Rebuild the site and student database from this checkout only (Python 3.9+)."""
import argparse
import hashlib
import re
import json
import os
from pathlib import Path
import sqlite3
import tempfile

BASE = Path(__file__).resolve().parent
WEB = ("mock18 testWindows labs lessons words samples papers items domains terms motion awards boards "
       "boardIds voices focus drills pairs lessonLinks workedExample teacherVoice").split()


def require(ok, message):
    if not ok:
        raise ValueError(message)


def encode(x):
    return json.dumps(x, ensure_ascii=False, separators=(',', ':'), allow_nan=False)


def unique(pairs):
    result = {}
    for key, value in pairs:
        require(key not in result, 'Duplicate JSON key: ' + key)
        result[key] = value
    return result


def load(key):
    return json.loads((BASE/'data'/(key+'.json')).read_text(encoding='utf-8-sig'),
                      object_pairs_hook=unique)


def generate(db, data, answers):
    db.executescript((BASE/'src/schema.sql').read_text(encoding='utf8'))

    def add(table, *values):
        placeholders = ','.join('?' for _ in values)
        db.execute('INSERT INTO ' + table + ' VALUES (' + placeholders + ')', values)

    add('metadata', 'schema_version', '5')
    require(set(data['mock18']) == {'G', 'A'}, 'Expected both tracks')
    stems = set()
    for track, papers in data['mock18'].items():
        require(len(papers) == 4, 'Expected four practice exams')
        for paper, record in enumerate(papers, 1):
            require(len(record['items']) == 50, 'Expected 50 questions')
            for n, q in enumerate(record['items'], 1):
                require(1 <= q['difficulty'] <= 5 and q['type'] and q['area'], 'Missing topic')
                for variant, item in enumerate([q, q['similar']]):
                    require(len(set(item['options'])) == len(item['options']) == 4 and
                            1 <= item['answer'] <= 4 and item['steps'], 'Check choices or solution')
                    signature = encode([item['q'], item.get('table'), item.get('figure'), item['options']])
                    require(signature not in stems, 'Duplicate mock question')
                    stems.add(signature)
                    add('practice_item', track, paper, n, variant, q['area'], q['type'],
                        q['difficulty'], item['answer'], encode({k: v for k, v in item.items() if k != 'similar'}))
    add('metadata', 'content_status', '학습 자료 초안')
    for code, name in data['domains'].items():
        add('domain', code, name)
    require(data['papers'].keys() == data['items'].keys(), 'Missing paper')
    all_ids, eligible = set(), set()
    for key, paper in data['papers'].items():
        items = data['items'][key]
        windows = data['testWindows'][key]
        require(re.fullmatch('[0-9a-f]{64}', windows['sha']), 'Question source: '+key)
        require(len(windows['items']) == len(items), 'Question count: '+key)
        for row, (page_no, *regions) in zip(items, windows['items']):
            require(page_no == row[3] and 1 <= len(regions) <= 2, 'Question page: '+key)
            for left, top, right, bottom in regions:
                require(0 <= left < right <= 1192 and 0 <= top < bottom <= 1684,
                        'Question region: '+key)
        require(int(paper['n']) == len(items), 'Paper length: '+key)
        for field in ('Q', 'K'):
            require(paper[field].startswith('https://olympiad.kchem.org/file/'), 'Official URL: '+key)
        add('paper', key, paper['year'], paper['level'], len(items),
            paper['Q'], paper['K'], paper['kp'])
        for number, row in enumerate(items, 1):
            domain, concept, skill, page, other, count = row[:6]
            uid = f'{key}-{number:02}'
            all_ids.add(uid)
            add('item', uid, key, number, page, domain, concept, skill, other)
            printed, accepted = answers[uid]
            require(len(accepted) == count and set(accepted) <= set('1234')
                    and count == len(set(accepted)) and count <= 2, 'Answer: '+uid)
            add('answer', uid, printed, accepted, ('삭제', '단일', '복수')[count])
            if count:
                eligible.add(uid)
    require(all_ids == answers.keys(), 'Unexpected answer key')
    require(eligible == data['pairs'].keys(), 'Incorrect drill coverage')
    for uid, (question, options, answer, steps) in data['drills'].items():
        require(type(answer) is int and 0 <= answer < 4 and len(options) == len(set(options)) == 4
                and len(steps) == 3 and all(isinstance(s, str) and s.strip()
                for s in [question, *options, *steps]), 'Drill: '+uid)
        add('custom_drill', uid, question, encode(options), answer, encode(steps))
    for key, uid in data['pairs'].items():
        direct = key == uid or data['boardIds'].get(key) == uid
        add('drill_link', key, uid, 'direct' if direct else 'concept-skill')
    tokens = set()
    dubbing = data['teacherVoice']
    used = set()
    def teacher_clip(key):
        record = dubbing.get(key)
        if record is None:
            return
        require(set(record) == {'hash', 'ms', 'lips'}, 'Unexpected media fields: '+key)
        duration, digest, lips = record['ms'], record['hash'], record['lips']
        require(re.fullmatch('[0-9a-f]{64}', digest) and 1000 < duration < 45000, 'Invalid dub: '+key)
        require(set(lips) <= set('0123456') and '6' in lips and '0' in lips and
                abs(len(lips)*40-duration) < 80, 'Invalid mouth animation: '+key)
        path = 'assets/anssaem/'+digest[:24]+'.mp3'
        require(hashlib.sha256((BASE/path).read_bytes()).hexdigest() == digest, 'Incorrect voice: '+key)
        used.add(key)
        add('teacher_audio', key, path, duration, digest)
        return path, 'anssaem-ai', duration, digest

    def clips(uid, board):
        if board.get('time'):
            require(uid == '2026-2-G-01' and len(board['time']) == len(board['steps']) == 4, 'Demo: '+uid)
            for i, duration in enumerate(board['time'], 1):
                vid = 'G01-'+str(i)
                path = 'assets/demo/'+vid+'.wav'
                digest = hashlib.sha256((BASE/path).read_bytes()).hexdigest()
                require(digest == data['voices'][vid][2] and data['motion'][vid], 'Demo audio: '+vid)
                yield i, path, 'anssaem-ai', round(duration*1000), digest
            return
        require(len(board['steps']) == len(board['audio']) == len(board['ms'])
                and board['speaker'] == 'heami', 'Narration: '+uid)
        flags = ['pen-'+t in dubbing for t in board['audio']]
        require(all(flags) or not any(flags), 'Incomplete teacher narration: '+uid)
        for i, (token, duration) in enumerate(zip(board['audio'], board['ms']), 1):
            require(re.fullmatch('[0-9a-f]{24}', token) and 1000 < duration < 45000, 'Clip: '+uid)
            path = 'assets/pen/'+token+'.mp3'
            digest = hashlib.sha256((BASE/path).read_bytes()).hexdigest()
            lips = data['motion']['pen-'+token]
            require(set(lips) <= set('0123456') and abs(len(lips)*40-duration) < 80, 'Mouth: '+uid)
            require(data['audioChecks'][token] == [duration, digest], 'Audio content: '+uid)
            tokens.add(token)
            selected = teacher_clip('pen-'+token)
            yield (i, *selected) if selected else (i, path, board['speaker'], duration, digest)

    for uid, board in data['boards'].items():
        require(board['mark'] == answers[uid][0] and len(board['steps']) >= 3, 'Board: '+uid)
        add('board', uid, encode(board))
        for clip in clips(uid, board):
            add('board_audio', uid, *clip)
    example = data['workedExample']
    list(clips('ratio-practice', example))
    add('concept_example', 'ratio-practice', encode(example))
    require(tokens == set(data['audioChecks']), 'Audio index mismatch')
    require({p.stem for p in (BASE/'assets/pen').glob('*.mp3')} == tokens, 'Unreferenced audio')
    require(set(data['boardIds']) == eligible - {'2024-1-H-04'}, 'Incomplete board links')
    for uid, source in data['boardIds'].items():
        require(uid in eligible and answers[uid][1] == answers[source][1], 'Board answer: '+uid)
        add('board_link', uid, source)
    for code, lessons in data['lessons'].items():
        for unit, u in lessons.items():
            require(code == u['domain'] and unit == str(u['book']), 'Lesson: '+code+unit)
            add('lesson', code, unit, u['title'], u['ask'], '\n'.join(u['explain']),
                u['example'], '\n'.join(u['steps']), u['trap'], u['quiz'], u['answer'])
            add('key_formula', code, unit, u['formula'], u['formulaNote'])
            options = u['options']
            require(len(options) == 3 and sum(o[2] for o in options) == 1, 'Quiz: '+code+unit)
            for pos, (choice, feedback, correct) in enumerate(options, 1):
                add('quiz_choice', code, unit, pos, choice, feedback, int(correct))
            require(len(data['focus'][code+unit]) == 7, 'Concept: '+code+unit)
            add('concept_demo', code+unit, encode(data['focus'][code+unit]))
    for uid, (code, unit, bridge) in data['lessonLinks'].items():
        require(uid in eligible and type(unit) is int and bridge.strip(), 'Lesson link: '+uid)
        add('lesson_link', uid, code, unit, bridge)
    for uid in eligible:
        if uid.startswith('2024-'):
            require(uid == data['pairs'][uid] and uid in data['lessonLinks'], 'Missing link: '+uid)
    for i, w in enumerate(data['words']):
        add('glossary', i, w['word'], w['domain'], w['meaning'], w['example'])
    for code, item in data['samples'].items():
        ref = f"{item['paper']}-{int(item['no']):02}"
        add('practice', 'LAB-'+code, code, ref, item['title'], item['idea'], item['question'],
            encode(item['steps']), item['answer'])
    for code, lab in data['labs'].items():
        present = [code+'-'+str(i) in dubbing for i in range(1, len(lab['steps'])+1)]
        require(not any(present) or (all(present) and code != 'BO'), 'Incomplete lab: '+code)
        for i, step in enumerate(lab['steps'], 1):
            teacher_clip(code+'-'+str(i))
            add('scene', code, i, lab['title'], *step[:3])
    require(used == set(dubbing), 'Unknown voice key')
    require({x.stem for x in (BASE/'assets/anssaem').glob('*.mp3')} ==
            {v['hash'][:24] for v in dubbing.values()}, 'Unused or missing teacher audio')
    db.commit()
    integrity(db)


def integrity(db):
    require(db.execute('PRAGMA integrity_check').fetchall() == [('ok',)], 'Database integrity')
    require(not db.execute('PRAGMA foreign_key_check').fetchall(), 'Invalid link')


def content(db):
    # Compare values, not SQLite page allocation or library version.
    tables = [t for t, in db.execute("SELECT name FROM sqlite_master WHERE type='table'")]
    return {t: set(db.execute('SELECT * FROM "'+t.replace('"', '""')+'"')) for t in tables}


def build(check=False):
    data = {key: load(key) for key in WEB}
    answers = load('answers')
    data['accepted15'] = {
        k: [answers[f'{k}-{n:02}'][1] for n in range(1, len(rows) + 1)]
        for k, rows in data['items'].items()
    }
    template = (BASE/'src/template.html').read_text(encoding='utf8')
    require(template.count('__DATA__') == 1, 'Expected one template placeholder')
    html = template.replace('__DATA__', encode(data).replace('</', '<\\/')).encode('utf8')
    page, database = BASE/'index.html', BASE/'classroom.sqlite3'
    with tempfile.TemporaryDirectory(dir=BASE) as folder:
        temp = Path(folder)
        db = sqlite3.connect(temp/'new.sqlite3')
        try:
            data['audioChecks'] = load('audioChecks')
            generate(db, data, answers)
            if check:
                require(page.read_bytes() == html, 'Outdated index.html')
                current = sqlite3.connect(database.as_uri()+'?mode=ro', uri=True)
                try:
                    integrity(current)
                    require(content(current) == content(db), 'Outdated classroom.sqlite3')
                finally:
                    current.close()
        finally:
            db.close()
        if not check:
            (temp/'new.html').write_bytes(html)
            os.replace(temp/'new.sqlite3', database)
            os.replace(temp/'new.html', page)
    print('Verified' if check else 'Built', len(data['papers']), 'papers,',
          len(data['drills']), 'drills,', len(data['lessonLinks']), 'lesson links')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true', help='Verify generated files without updating them')
    build(parser.parse_args().check)
