#!/bin/sh

# Tunggu sampai database siap
until pg_isready -h db -p 5432 -U postgres; do
  echo "Menunggu PostgreSQL siap..."
  sleep 2
done

echo "db:5432 - accepting connections"
echo "Menjalankan Flask app..."

# Debug: tampilkan file yang ada
ls -la

# Jalankan Flask
exec python main.py

# Jika sampai sini, berarti python gagal
echo "Gagal menjalankan Flask!"
