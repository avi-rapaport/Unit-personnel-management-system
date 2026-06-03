# Soldier Management CRUD Project

## Data Model & ID Management

Our data model is built using **Pydantic's `BaseModel` (`ValidSoldier`)** together with a Python **`Enum` (`SoldierRank`)** to enforce strict type safety and data validation for every soldier object.

This ensures that incoming request payloads automatically conform to the expected schema:

| Field       | Type                 |
| ----------- | -------------------- |
| `id`        | Integer              |
| `full_name` | String               |
| `rank`      | Enum (`SoldierRank`) |
| `status`    | String               |

Soldier IDs are managed client-side through the request body during creation. The backend uses a helper function, **`find_soldier_by_id()`**, to perform real-time verification against the local **`soldiers.json`** file.

This persistence layer guarantees that:

* Soldier IDs remain unique.
* Duplicate records are prevented during `POST` requests.
* Existing records are verified before `PUT` and `DELETE` operations.

---

## Challenges & Solutions

During development, we addressed the challenge of data persistence using a flat JSON file structure by implementing dedicated I/O helper functions with detailed logging capabilities.

### Error Handling

We handled several edge cases, including:

* Missing database files.
* Corrupted JSON data.
* `JSONDecodeError` exceptions.

When such issues occur, the system automatically resets the database file to an empty list:

```json
[]
```

while recording the incident in the application logs.

### Logging & Observability

To improve application observability and simplify debugging, we integrated a custom logging configuration that writes logs to:

```text
system.log
```

The logging system tracks:

* Route entry and exit points.
* Endpoint execution flow.
* Warning messages.
* Error details and line numbers.

This significantly improved troubleshooting and monitoring throughout development.

---

# How to Run the Project

## 1. Install Dependencies

Install all required dependencies using:

```bash
pip install -r requirements.txt
```

## 2. Run the Application

Start the FastAPI server with:

```bash
uvicorn main:app --reload
```

The application will be available locally once the server starts successfully.
