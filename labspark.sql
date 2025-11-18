CREATE TABLE labs (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name VARCHAR(100) NOT NULL UNIQUE,
    type VARCHAR(50) NOT NULL,  -- vagrant, docker, k8s, terraform
    path VARCHAR(255),           -- chemin sur le disque
    host_machine VARCHAR(100),   -- machine hôte
    status VARCHAR(20),          -- active, inactive, error
    description TEXT,
    configuration JSON,          -- config spécifique au type
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    updated_at DATETIME DEFAULT CURRENT_TIMESTAMP
);
