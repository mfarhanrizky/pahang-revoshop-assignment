import uuid
from decimal import Decimal

from extensions import db
from models import Category, Product


def _create_category_in_db(name="Electronics", description="Gadgets"):
    category = Category(name=name, description=description)
    db.session.add(category)
    db.session.commit()
    return category


def _create_product_in_db(
    category_id,
    name="Wireless Mouse",
    description="Mouse nirkabel",
    price=Decimal("150000.00"),
    stock=10,
):
    product = Product(
        category_id=category_id,
        name=name,
        description=description,
        price=price,
        stock=stock,
    )
    db.session.add(product)
    db.session.commit()
    return product


# -------------------- GET /categories --------------------


def test_get_categories_empty(client):
    response = client.get("/categories")
    body = response.get_json()

    assert response.status_code == 200
    assert body["status"] == "success"
    assert body["data"] == []


def test_get_categories_success(client):
    _create_category_in_db(name="Fashion", description="Pakaian")
    _create_category_in_db(name="Electronics", description="Gadgets")

    response = client.get("/categories")
    body = response.get_json()

    assert response.status_code == 200
    assert body["status"] == "success"
    assert len(body["data"]) == 2
    assert [item["name"] for item in body["data"]] == ["Electronics", "Fashion"]
    assert "created_at" in body["data"][0]
    assert body["data"][0]["products"] == []


# -------------------- GET /categories/<id> --------------------


def test_get_category_by_id_success_with_products(client):
    category = _create_category_in_db(name="Electronics", description="Gadgets")
    product = _create_product_in_db(category_id=category.id)
    cat_id = str(category.id)
    prod_id = str(product.id)

    response = client.get(f"/categories/{cat_id}")
    body = response.get_json()

    assert response.status_code == 200
    assert body["status"] == "success"
    assert body["data"]["id"] == cat_id
    assert body["data"]["name"] == "Electronics"
    assert body["data"]["description"] == "Gadgets"
    assert len(body["data"]["products"]) == 1
    assert body["data"]["products"][0]["id"] == prod_id
    assert body["data"]["products"][0]["name"] == "Wireless Mouse"
    assert body["data"]["products"][0]["price"] == 150000.0
    assert body["data"]["products"][0]["stock"] == 10


def test_get_category_by_id_not_found(client):
    response = client.get(f"/categories/{uuid.uuid4()}")
    body = response.get_json()

    assert response.status_code == 404
    assert body["status"] == "error"
    assert body["message"] == "Category not found"


def test_get_category_by_id_invalid_uuid(client):
    response = client.get("/categories/bukan-uuid")
    body = response.get_json()

    assert response.status_code == 400
    assert body["status"] == "error"
    assert body["message"] == "Format ID not valid!"


# -------------------- POST /categories --------------------


def test_create_category_success(client, admin_headers):
    response = client.post(
        "/categories",
        json={"name": "  Electronics  ", "description": "  Gadgets  "},
        headers=admin_headers,
    )
    body = response.get_json()

    assert response.status_code == 201
    assert body["status"] == "success"
    assert body["data"]["name"] == "Electronics"
    assert body["data"]["description"] == "Gadgets"
    assert body["data"]["products"] == []
    assert "id" in body["data"]


def test_create_category_unauthorized(client):
    response = client.post("/categories", json={"name": "Books"})
    body = response.get_json()

    assert response.status_code == 401
    assert "msg" in body


def test_create_category_forbidden_for_customer(client, customer_headers):
    response = client.post(
        "/categories",
        json={"name": "Books"},
        headers=customer_headers,
    )
    body = response.get_json()

    assert response.status_code == 403
    assert body["status"] == "error"
    assert body["message"] == "Admin access required"


def test_create_category_missing_name(client, admin_headers):
    response = client.post(
        "/categories",
        json={"description": "Tanpa nama"},
        headers=admin_headers,
    )
    body = response.get_json()

    assert response.status_code == 400
    assert body["status"] == "error"
    assert body["message"] == "Category name must be filled!"


def test_create_category_duplicate_name(client, admin_headers):
    _create_category_in_db(name="Electronics")

    response = client.post(
        "/categories",
        json={"name": "Electronics", "description": "Duplikat"},
        headers=admin_headers,
    )
    body = response.get_json()

    assert response.status_code == 400
    assert body["status"] == "error"
    assert body["message"] == "Category name already exists!"


def test_create_category_name_too_long(client, admin_headers):
    response = client.post(
        "/categories",
        json={"name": "a" * 151},
        headers=admin_headers,
    )
    body = response.get_json()

    assert response.status_code == 400
    assert body["status"] == "error"
    assert body["message"] == "Category name too long!"


# -------------------- PUT /categories/<id> --------------------


def test_update_category_success(client, admin_headers):
    category = _create_category_in_db(name="Old Name", description="Old Desc")
    cat_id = str(category.id)

    response = client.put(
        f"/categories/{cat_id}",
        json={"name": "New Name", "description": "New Desc"},
        headers=admin_headers,
    )
    body = response.get_json()

    assert response.status_code == 200
    assert body["status"] == "success"
    assert body["data"]["id"] == cat_id
    assert body["data"]["name"] == "New Name"
    assert body["data"]["description"] == "New Desc"


def test_update_category_partial_keeps_description(client, admin_headers):
    category = _create_category_in_db(name="Electronics", description="Tetap ada")
    cat_id = str(category.id)

    response = client.put(
        f"/categories/{cat_id}",
        json={"name": "Audio"},
        headers=admin_headers,
    )
    body = response.get_json()

    assert response.status_code == 200
    assert body["status"] == "success"
    assert body["data"]["name"] == "Audio"
    assert body["data"]["description"] == "Tetap ada"


def test_update_category_unauthorized(client):
    category = _create_category_in_db()
    response = client.put(f"/categories/{category.id}", json={"name": "New"})

    assert response.status_code == 401
    assert "msg" in response.get_json()


def test_update_category_forbidden_for_customer(client, customer_headers):
    category = _create_category_in_db()
    response = client.put(
        f"/categories/{category.id}",
        json={"name": "New"},
        headers=customer_headers,
    )
    body = response.get_json()

    assert response.status_code == 403
    assert body["status"] == "error"
    assert body["message"] == "Admin access required"


def test_update_category_not_found(client, admin_headers):
    response = client.put(
        f"/categories/{uuid.uuid4()}",
        json={"name": "Ghost"},
        headers=admin_headers,
    )
    body = response.get_json()

    assert response.status_code == 404
    assert body["status"] == "error"
    assert body["message"] == "Category not found"


def test_update_category_invalid_uuid(client, admin_headers):
    response = client.put(
        "/categories/bukan-uuid",
        json={"name": "Invalid"},
        headers=admin_headers,
    )
    body = response.get_json()

    assert response.status_code == 400
    assert body["status"] == "error"
    assert body["message"] == "Format ID not valid!"


def test_update_category_blank_name(client, admin_headers):
    category = _create_category_in_db()
    response = client.put(
        f"/categories/{category.id}",
        json={"name": "   "},
        headers=admin_headers,
    )
    body = response.get_json()

    assert response.status_code == 400
    assert body["status"] == "error"
    assert body["message"] == "Category name must be filled!"


def test_update_category_duplicate_name(client, admin_headers):
    _create_category_in_db(name="Electronics")
    second = _create_category_in_db(name="Fashion")

    response = client.put(
        f"/categories/{second.id}",
        json={"name": "Electronics"},
        headers=admin_headers,
    )
    body = response.get_json()

    assert response.status_code == 400
    assert body["status"] == "error"
    assert body["message"] == "Category name already exists!"


# -------------------- DELETE /categories/<id> --------------------


def test_delete_category_success(client, admin_headers):
    category = _create_category_in_db(name="Temporary")
    cat_id = str(category.id)

    response = client.delete(f"/categories/{cat_id}", headers=admin_headers)
    body = response.get_json()

    assert response.status_code == 200
    assert body["status"] == "success"
    assert body["message"] == "Category deleted"

    check_response = client.get(f"/categories/{cat_id}")
    assert check_response.status_code == 404


def test_delete_category_unauthorized(client):
    category = _create_category_in_db()
    response = client.delete(f"/categories/{category.id}")

    assert response.status_code == 401
    assert "msg" in response.get_json()


def test_delete_category_forbidden_for_customer(client, customer_headers):
    category = _create_category_in_db()
    response = client.delete(
        f"/categories/{category.id}",
        headers=customer_headers,
    )
    body = response.get_json()

    assert response.status_code == 403
    assert body["status"] == "error"
    assert body["message"] == "Admin access required"


def test_delete_category_not_found(client, admin_headers):
    response = client.delete(
        f"/categories/{uuid.uuid4()}",
        headers=admin_headers,
    )
    body = response.get_json()

    assert response.status_code == 404
    assert body["status"] == "error"
    assert body["message"] == "Category not found"


def test_delete_category_invalid_uuid(client, admin_headers):
    response = client.delete("/categories/bukan-uuid", headers=admin_headers)
    body = response.get_json()

    assert response.status_code == 400
    assert body["status"] == "error"
    assert body["message"] == "Format ID not valid!"


def test_delete_category_blocked_with_products(client, admin_headers):
    category = _create_category_in_db(name="Electronics")
    _create_product_in_db(category_id=category.id)

    response = client.delete(
        f"/categories/{category.id}",
        headers=admin_headers,
    )
    body = response.get_json()

    assert response.status_code == 400
    assert body["status"] == "error"
    assert (
        body["message"]
        == "Cannot delete category because it still has associated products!"
    )