# FoodBudget - Database ER Diagram

```mermaid
erDiagram

    USERS ||--o{ RESTAURANTS : owns
    CITIES ||--o{ RESTAURANTS : contains

    RESTAURANTS ||--o{ RESTAURANT_IMAGES : has
    RESTAURANTS ||--o{ CATEGORIES : has
    CATEGORIES ||--o{ MENU_ITEMS : contains

    USERS ||--o{ REGISTRATION_PAYMENTS : makes

    USERS ||--o{ CARTS : creates
    RESTAURANTS ||--o{ CARTS : selected_for
    CARTS ||--o{ CART_ITEMS : contains
    MENU_ITEMS ||--o{ CART_ITEMS : selected_as

    USERS ||--o{ FAVORITES : saves
    RESTAURANTS ||--o{ FAVORITES : receives

    USERS {
        bigint id PK
        string username
        string email
        string role
    }

    CITIES {
        bigint id PK
        string city_name
        string state
    }

    RESTAURANTS {
        bigint id PK
        bigint owner_id FK
        bigint city_id FK
        string restaurant_name
        string address
        string phone
        string approval_status
    }

    RESTAURANT_IMAGES {
        bigint id PK
        bigint restaurant_id FK
        string image_url
        string image_type
        string alt_text
        int display_order
        timestamp uploaded_at
    }

    CATEGORIES {
        bigint id PK
        bigint restaurant_id FK
        string category_name
        string description
        boolean is_active
        timestamp created_at
    }

    MENU_ITEMS {
        bigint id PK
        bigint category_id FK
        string food_name
        string description
        decimal price
        string food_image
        string food_type
        boolean is_available
        timestamp created_at
        timestamp updated_at
    }

    REGISTRATION_PAYMENTS {
        bigint id PK
        bigint user_id FK
        decimal amount
        string gateway_order_id
        string gateway_payment_id
        string status
        timestamp paid_at
        timestamp created_at
    }

    CARTS {
        bigint id PK
        bigint customer_id FK
        bigint restaurant_id FK
        decimal budget
        timestamp created_at
        timestamp updated_at
    }

    CART_ITEMS {
        bigint id PK
        bigint cart_id FK
        bigint menu_item_id FK
        int quantity
        timestamp added_at
    }

    FAVORITES {
        bigint id PK
        bigint customer_id FK
        bigint restaurant_id FK
        timestamp created_at
    }
```