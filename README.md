# ДЗ № 3 — запись на приём

Поиск слотов получает имя специалиста SQL-соединением. Повторное чтение использует кеш одного процесса.

Python 3.14, PostgreSQL, k6 из PATH или `.tools/k6.exe`. В `.env` укажи `DATABASE_URL` для `ilya_safronov_hw3_after`, `DB_SCHEMA=ilya_safronov`, `APP_PORT=8030`, `APP_USERNAME=demo` и `APP_PASSWORD=demo123`. Для тестов нужна одноимённая база с суффиксом `_test`.

```powershell
pip install -r requirements.txt
python -m load.run --mode prepare
python -m scripts.run
```

Сервис работает на http://127.0.0.1:8030. `SCHEDULE_CACHE=0` выключает кеш. `CACHE_INSPECT=1` включает просмотр по адресу `/__cache` с HTTP Basic. Используй один worker.

Перед нагрузкой останови сервер. `python -m load.run --mode all` запускает обе серии, `python -m load.analyze` собирает результаты. `python -m scripts.test_postgres` запускает тесты контракта.
