-- Run once in an empty, disposable teaching database.
CREATE TABLE accounts (id INTEGER PRIMARY KEY, display_name TEXT NOT NULL);
CREATE TABLE current_votes (
    poll_id INTEGER NOT NULL,
    voter_id INTEGER NOT NULL REFERENCES accounts(id),
    choice TEXT NOT NULL CHECK (choice IN ('A', 'B')),
    PRIMARY KEY (poll_id, voter_id)
);
INSERT INTO accounts VALUES (8, 'Sam'), (9, 'Sam');
INSERT INTO current_votes VALUES (41, 8, 'B'), (41, 9, 'B'), (42, 8, 'A');
