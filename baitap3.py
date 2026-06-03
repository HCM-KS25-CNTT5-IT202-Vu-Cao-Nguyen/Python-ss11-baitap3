
product_list = [
    {
        "product_id": "SP001",
        "product_name": "Áo polo nam",
        "price": 299000,
        "quantity": 20
    },
    {
        "product_id": "SP002",
        "product_name": "Quần kaki nam",
        "price": 399000,
        "quantity": 15
    },
    {
        "product_id": "SP003",
        "product_name": "Váy công sở nữ",
        "price": 459000,
        "quantity": 10
    }
]

def normalize_product_id(product_id):
    return product_id.strip().upper()


def find_product(product_id):
    for product in product_list:
        if product["product_id"] == product_id:
            return product
    return None


def get_positive_integer(message):
    while True:
        value = input(message).strip()

        if not value.isdigit():
            print("Giá/Số lượng không hợp lệ")
            continue

        value = int(value)

        if value <= 0:
            print("Giá/Số lượng không hợp lệ")
            continue

        return value


def display_products():
    if len(product_list) == 0:
        print("Danh sách sản phẩm hiện đang trống.")
        return

    print("\nDanh sách sản phẩm hiện tại:")

    for index, product in enumerate(product_list, start=1):
        print(
            f"{index}. "
            f"Mã SP: {product['product_id']} | "
            f"Tên: {product['product_name']} | "
            f"Giá: {product['price']} | "
            f"Số lượng: {product['quantity']}"
        )

while True:

    print("\n===== HỆ THỐNG QUẢN LÝ SẢN PHẨM YODY =====")
    print("1. Hiển thị danh sách sản phẩm")
    print("2. Thêm sản phẩm mới")
    print("3. Cập nhật thông tin sản phẩm")
    print("4. Xóa sản phẩm theo mã")
    print("5. Thoát chương trình")

    choice = input("Nhập lựa chọn: ").strip()

    if not choice.isdigit():
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")
        continue

    choice = int(choice)

    if choice == 1:
        display_products()

    elif choice == 2:

        product_id = normalize_product_id(
            input("Nhập mã sản phẩm: ")
        )

        if find_product(product_id):
            print("Mã sản phẩm bị trùng")
            continue

        product_name = input(
            "Nhập tên sản phẩm: "
        ).strip()

        price = get_positive_integer(
            "Nhập giá sản phẩm: "
        )

        quantity = get_positive_integer(
            "Nhập số lượng sản phẩm: "
        )

        new_product = {
            "product_id": product_id,
            "product_name": product_name,
            "price": price,
            "quantity": quantity
        }

        product_list.append(new_product)

        print("Thêm sản phẩm thành công")

    elif choice == 3:

        product_id = normalize_product_id(
            input("Nhập mã sản phẩm cần cập nhật: ")
        )

        product = find_product(product_id)

        if product is None:
            print(
                "Không tìm thấy mã sản phẩm cần cập nhật!"
            )
            continue

        product["product_name"] = input(
            "Nhập tên mới: "
        ).strip()

        product["price"] = get_positive_integer(
            "Nhập giá mới: "
        )

        product["quantity"] = get_positive_integer(
            "Nhập số lượng mới: "
        )

        print("Cập nhật sản phẩm thành công")

    elif choice == 4:

        product_id = normalize_product_id(
            input("Nhập mã sản phẩm cần xóa: ")
        )

        product = find_product(product_id)

        if product is None:
            print(
                "Không tìm thấy mã sản phẩm cần xoá!"
            )
            continue

        product_list.remove(product)

        print("Xóa sản phẩm thành công")

    elif choice == 5:
        print("Thoát chương trình.")
        break

    else:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")