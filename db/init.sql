CREATE TABLE IF NOT EXISTS barang (
    id SERIAL PRIMARY KEY,
    code_item TEXT,
    description TEXT,
    brand TEXT,
    peruntukan TEXT,
    spesifikasi TEXT,
    gambar TEXT
);
