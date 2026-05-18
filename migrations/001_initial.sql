CREATE TABLE projects (
    id UUID PRIMARY KEY,
    project_name TEXT,
    country TEXT,
    province TEXT,
    city TEXT,
    address TEXT,
    budget_usd NUMERIC,
    lifecycle_stage TEXT,
    created_at TIMESTAMP
);

CREATE TABLE entities (
    id UUID PRIMARY KEY,
    entity_name TEXT,
    entity_type TEXT,
    stock_ticker TEXT
);
