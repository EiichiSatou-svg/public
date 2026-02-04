CREATE TABLE tasks (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(255) NOT NULL,
    description TEXT,
    staff VARCHAR(100),
    deadline DATE,
    status VARCHAR(50)
);