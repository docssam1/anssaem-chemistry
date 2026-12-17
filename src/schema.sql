PRAGMA foreign_keys=ON;
CREATE TABLE metadata(key TEXT PRIMARY KEY, value TEXT NOT NULL);
CREATE TABLE domain(code TEXT PRIMARY KEY, name TEXT NOT NULL);
CREATE TABLE paper(id TEXT PRIMARY KEY, session TEXT NOT NULL, level TEXT NOT NULL,
 printed_count INTEGER NOT NULL, question_url TEXT, answer_url TEXT, answer_page INTEGER);
CREATE TABLE item(id TEXT PRIMARY KEY, paper_id TEXT NOT NULL REFERENCES paper(id),
 number INTEGER NOT NULL, pdf_page INTEGER, domain TEXT REFERENCES domain(code),
 concept TEXT, skill TEXT, other_track_number INTEGER, UNIQUE(paper_id,number));
CREATE TABLE answer(item_id TEXT PRIMARY KEY REFERENCES item(id), printed_mark TEXT,
 accepted_options TEXT, status TEXT);
CREATE TABLE custom_drill(id TEXT PRIMARY KEY, question TEXT NOT NULL,
 options_json TEXT NOT NULL, answer_index INTEGER NOT NULL CHECK(answer_index BETWEEN 0 AND 3),
 steps_json TEXT NOT NULL);
CREATE TABLE drill_link(original_id TEXT PRIMARY KEY REFERENCES item(id),
 drill_id TEXT NOT NULL REFERENCES custom_drill(id), relation TEXT NOT NULL);
CREATE TABLE lesson(domain TEXT REFERENCES domain(code), unit_id INTEGER,
 title TEXT, opening_question TEXT, explanation TEXT, example TEXT, worked_steps TEXT,
 misconception TEXT, quiz TEXT, reasoned_answer TEXT, PRIMARY KEY(domain,unit_id));
CREATE TABLE key_formula(domain TEXT, unit_id INTEGER, tex TEXT, explanation TEXT,
 PRIMARY KEY(domain,unit_id), FOREIGN KEY(domain,unit_id) REFERENCES lesson(domain,unit_id));
CREATE TABLE quiz_choice(domain TEXT, unit_id INTEGER, position INTEGER, choice TEXT,
 feedback TEXT, correct INTEGER CHECK(correct IN (0,1)),
 PRIMARY KEY(domain,unit_id,position), FOREIGN KEY(domain,unit_id) REFERENCES lesson(domain,unit_id));
CREATE TABLE glossary(term_id INTEGER PRIMARY KEY, word TEXT, domain TEXT REFERENCES domain(code),
 meaning TEXT, example TEXT);
CREATE TABLE practice(id TEXT PRIMARY KEY, domain TEXT REFERENCES domain(code),
 linked_item TEXT REFERENCES item(id), title TEXT, concept_note TEXT, question TEXT,
 steps_json TEXT, final_answer TEXT);
CREATE TABLE concept_demo(id TEXT PRIMARY KEY, demo_json TEXT NOT NULL);
CREATE TABLE scene(domain TEXT REFERENCES domain(code), position INTEGER, question TEXT,
 title TEXT, explanation TEXT, formula_tex TEXT, PRIMARY KEY(domain,position));
CREATE TABLE board(id TEXT PRIMARY KEY REFERENCES item(id), lesson_json TEXT NOT NULL);
CREATE TABLE board_audio(board_id TEXT NOT NULL REFERENCES board(id),step_index INTEGER NOT NULL CHECK(step_index>=1),audio_path TEXT NOT NULL,speaker TEXT NOT NULL,duration_ms INTEGER NOT NULL CHECK(duration_ms>0),sha256 TEXT NOT NULL,PRIMARY KEY(board_id,step_index));
CREATE TABLE concept_example(id TEXT PRIMARY KEY,lesson_json TEXT NOT NULL);
CREATE TABLE board_link(item_id TEXT PRIMARY KEY REFERENCES item(id), board_id TEXT NOT NULL REFERENCES board(id));
CREATE TABLE lesson_link(item_id TEXT PRIMARY KEY REFERENCES item(id), domain TEXT NOT NULL,
 unit_id INTEGER NOT NULL, bridge TEXT NOT NULL, FOREIGN KEY(domain,unit_id) REFERENCES lesson(domain,unit_id));
CREATE TABLE teacher_audio(clip_id TEXT PRIMARY KEY, audio_path TEXT NOT NULL, duration_ms INTEGER NOT NULL CHECK(duration_ms>0), sha256 TEXT NOT NULL);
CREATE TABLE practice_item(track TEXT NOT NULL, paper INTEGER NOT NULL, number INTEGER NOT NULL,
 variant INTEGER NOT NULL, area TEXT NOT NULL, topic TEXT NOT NULL, difficulty INTEGER NOT NULL,
 answer INTEGER NOT NULL, payload TEXT NOT NULL, PRIMARY KEY(track,paper,number,variant));
