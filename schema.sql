CREATE TABLE IF NOT EXISTS users (
    id       SERIAL PRIMARY KEY,
    username VARCHAR(80)  UNIQUE NOT NULL,
    email    VARCHAR(120) UNIQUE NOT NULL,
    password VARCHAR(256) NOT NULL
);

CREATE TABLE IF NOT EXISTS tasks (
    id           SERIAL PRIMARY KEY,
    title        VARCHAR(200) NOT NULL,
    description  TEXT,
    priority     VARCHAR(20) DEFAULT 'medium',
    status       VARCHAR(20) DEFAULT 'pending',
    created_date TIMESTAMP   DEFAULT NOW(),
    user_id      INTEGER REFERENCES users(id) ON DELETE CASCADE
);