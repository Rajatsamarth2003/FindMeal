
# Database Design

## Project Name
FoodBudget

## Database
PostgreSQL

## Backend
Python Django

## ORM
Django ORM

## Database Purpose
To store and manage all platform data.

## Main Entities
1. Users
2. Cities
3. Restaurants
4. Restaurant Images
5. Categories
6. Menu Items
7. Registration Payments
8. Carts
9. Cart Items
10. Favorites












# 1. Users Table

| Column | Data Type | Constraint |
|---|---|---|
| id | BIGINT | PRIMARY KEY |
| username | VARCHAR(150) | NOT NULL |
| email | VARCHAR(254) | UNIQUE |
| password | VARCHAR(128) | NOT NULL |
| role | VARCHAR(30) | NOT NULL |
| is_active | BOOLEAN | DEFAULT TRUE |
| created_at | TIMESTAMP | NOT NULL |

Purpose:
Stores all platform user accounts.

Roles:
- SUPER_ADMIN
- RESTAURANT_ADMIN
- CUSTOMER


# 2. Cities Table

| Column | Data Type | Constraint |
|---|---|---|
| id | BIGINT | PRIMARY KEY |
| city_name | VARCHAR(100) | NOT NULL |
| state | VARCHAR(100) | NOT NULL |
| is_active | BOOLEAN | DEFAULT TRUE |
| created_at | TIMESTAMP | NOT NULL, DEFAULT CURRENT_TIMESTAMP |

## Example Records

| id | city_name | state | is_active |
|---|---|---|---|
| 1 | Nagpur | Maharashtra | TRUE |
| 2 | Pune | Maharashtra | TRUE |
| 3 | Mumbai | Maharashtra | TRUE |
| 4 | Delhi | Delhi | TRUE |

## Purpose

Stores city information where restaurants
are available.
 
## Constraints

- id must be unique.
- city_name cannot be empty.
- state cannot be empty.
- is_active is TRUE by default.
- City names should be unique within a state.


# Relationships

Users -> Restaurants:
One-to-Many (1:N)

Cities -> Restaurants:
One-to-Many (1:N)

Note:
Restaurant table will contain owner_id
and city_id as foreign keys.




# 3. Restaurants Table

| Column | Data Type | Constraint |
|---|---|---|
| id | BIGINT | PRIMARY KEY |
| owner_id | BIGINT | FOREIGN KEY REFERENCES Users(id) |
| city_id | BIGINT | FOREIGN KEY REFERENCES Cities(id) |
| restaurant_name | VARCHAR(200) | NOT NULL |
| address | TEXT | NOT NULL |
| phone | VARCHAR(15) | NOT NULL |
| description | TEXT | NULL |
| approval_status | VARCHAR(20) | DEFAULT 'PENDING' |
| rejection_reason | TEXT | NULL |
| created_at | TIMESTAMP | DEFAULT CURRENT_TIMESTAMP |

## Example Records

| id | owner_id | city_id | restaurant_name | approval_status |
|---|---|---|---|---|
| 101 | 2 | 1 | Hotel Sai | APPROVED |
| 102 | 3 | 1 | Hotel Raj | PENDING |
| 103 | 4 | 2 | Hotel Pune | REJECTED |

## Purpose

Stores restaurant details, owner information,
city information and approval status.

## Foreign Keys

- owner_id references Users(id).
- city_id references Cities(id).

## Constraints

- Every restaurant must have an owner.
- Every restaurant must belong to a city.
- Restaurant name cannot be empty.
- Phone number cannot be empty.
- Approval status must be PENDING,
  APPROVED or REJECTED.
- Only approved restaurants are publicly visible.
- Rejection reason is required when rejected.




# 4. Restaurant Images Table

| Column | Data Type | Constraint |
|---|---|---|
| id | BIGINT | PRIMARY KEY |
| restaurant_id | BIGINT | FOREIGN KEY REFERENCES Restaurants(id) |
| image_url | VARCHAR(500) | NOT NULL |
| image_type | VARCHAR(20) | NOT NULL |
| alt_text | VARCHAR(200) | NULL |
| display_order | INTEGER | DEFAULT 0 |
| uploaded_at | TIMESTAMP | DEFAULT CURRENT_TIMESTAMP |

## Example Records

| id | restaurant_id | image_type | image_url |
|---|---|---|---|
| 1 | 101 | LOGO | hotel/logo.jpg |
| 2 | 101 | GALLERY | hotel/interior.jpg |
| 3 | 101 | GALLERY | hotel/exterior.jpg |

## Purpose

Stores restaurant logos and gallery images.

## Foreign Keys

- restaurant_id references Restaurants(id).

## Constraints

- Every image must belong to a restaurant.
- image_url cannot be empty.
- image_type must be LOGO or GALLERY.
- display_order cannot be negative.
- A restaurant should have only one active logo.



# 5. Categories Table

| Column | Data Type | Constraint |
|---|---|---|
| id | BIGINT | PRIMARY KEY |
| restaurant_id | BIGINT | FOREIGN KEY REFERENCES Restaurants(id) |
| category_name | VARCHAR(100) | NOT NULL |
| description | TEXT | NULL |
| is_active | BOOLEAN | DEFAULT TRUE |
| created_at | TIMESTAMP | DEFAULT CURRENT_TIMESTAMP |

## Example Records

| id | restaurant_id | category_name |
|---|---|---|
| 1 | 101 | Starters |
| 2 | 101 | Main Course |
| 3 | 101 | Drinks |
| 4 | 101 | Desserts |
| 5 | 102 | Starters |

## Purpose

Stores menu categories for each restaurant.

## Foreign Keys

- restaurant_id references Restaurants(id).

## Constraints

- Every category must belong to a restaurant.
- category_name cannot be empty.
- Category name should be unique
  within the same restaurant.
- is_active is TRUE by default.


# 6. Menu Items Table

| Column | Data Type | Constraint |
|---|---|---|
| id | BIGINT | PRIMARY KEY |
| category_id | BIGINT | FOREIGN KEY REFERENCES Categories(id) |
| food_name | VARCHAR(200) | NOT NULL |
| description | TEXT | NULL |
| price | NUMERIC(10,2) | NOT NULL |
| food_image | VARCHAR(500) | NULL |
| food_type | VARCHAR(20) | NOT NULL |
| is_available | BOOLEAN | DEFAULT TRUE |
| created_at | TIMESTAMP | DEFAULT CURRENT_TIMESTAMP |
| updated_at | TIMESTAMP | DEFAULT CURRENT_TIMESTAMP |

## Example Records

| id | category_id | food_name | price | food_type | is_available |
|---|---|---|---|---|---|
| 101 | 2 | Veg Biryani | 120.00 | VEG | TRUE |
| 102 | 1 | Paneer Tikka | 180.00 | VEG | TRUE |
| 103 | 3 | Cold Coffee | 90.00 | VEG | FALSE |

## Purpose

Stores food items, prices, descriptions,
images and availability.

## Foreign Keys

- category_id references Categories(id).

## Constraints

- Every food item must belong to a category.
- Food name cannot be empty.
- Price cannot be negative.
- Food type must be VEG, NON_VEG or OTHER.
- Food availability is TRUE by default.
- Food price must be stored using NUMERIC(10,2).



# 7. Registration Payments Table

| Column | Data Type | Constraint |
|---|---|---|
| id | BIGINT | PRIMARY KEY |
| user_id | BIGINT | FOREIGN KEY REFERENCES Users(id) |
| amount | NUMERIC(10,2) | NOT NULL |
| gateway_order_id | VARCHAR(100) | UNIQUE |
| gateway_payment_id | VARCHAR(100) | UNIQUE, NULL |
| status | VARCHAR(20) | DEFAULT 'PENDING' |
| paid_at | TIMESTAMP | NULL |
| created_at | TIMESTAMP | DEFAULT CURRENT_TIMESTAMP |

## Example Records

| id | user_id | amount | status |
|---|---|---|---|
| 1 | 2 | 999.00 | SUCCESS |
| 2 | 3 | 999.00 | PENDING |
| 3 | 4 | 999.00 | FAILED |

## Purpose

Stores one-time restaurant admin registration
payment records.

## Foreign Keys

- user_id references Users(id).

## Constraints

- Every payment must belong to a user.
- Amount must be greater than zero.
- Payment status must be PENDING, SUCCESS or FAILED.
- Gateway transaction IDs must be unique when present.
- Only verified successful payments can activate
  restaurant admin registration.



# 8. Carts Table

| Column | Data Type | Constraint |
|---|---|---|
| id | BIGINT | PRIMARY KEY |
| customer_id | BIGINT | FOREIGN KEY REFERENCES Users(id), NULL |
| restaurant_id | BIGINT | FOREIGN KEY REFERENCES Restaurants(id) |
| budget | NUMERIC(10,2) | NULL |
| created_at | TIMESTAMP | DEFAULT CURRENT_TIMESTAMP |
| updated_at | TIMESTAMP | DEFAULT CURRENT_TIMESTAMP |

## Purpose

Stores customer cart information,
selected restaurant and available budget.

## Foreign Keys

- customer_id references Users(id).
- restaurant_id references Restaurants(id).

## Constraints

- Every cart must belong to one restaurant.
- Customer ID can be NULL for guest users.
- Budget cannot be negative.



# 9. Cart Items Table

| Column | Data Type | Constraint |
|---|---|---|
| id | BIGINT | PRIMARY KEY |
| cart_id | BIGINT | FOREIGN KEY REFERENCES Carts(id) |
| menu_item_id | BIGINT | FOREIGN KEY REFERENCES Menu_Items(id) |
| quantity | INTEGER | NOT NULL |
| added_at | TIMESTAMP | DEFAULT CURRENT_TIMESTAMP |

## Example Records

| id | cart_id | menu_item_id | quantity |
|---|---|---|---|
| 1 | 1 | 101 | 1 |
| 2 | 1 | 102 | 1 |
| 3 | 1 | 103 | 2 |

## Purpose

Stores selected food items and their quantities.

## Constraints

- Every cart item must belong to a cart.
- Every cart item must reference a menu item.
- Quantity must be greater than zero.
- The same menu item should not be duplicated
  within the same cart.



# 10. Favorites Table

| Column Name | Data Type | Constraints |
|---|---|---|
| id | BIGINT | PRIMARY KEY |
| customer_id | BIGINT | FOREIGN KEY REFERENCES Users(id) |
| restaurant_id | BIGINT | FOREIGN KEY REFERENCES Restaurants(id) |
| created_at | TIMESTAMP | DEFAULT CURRENT_TIMESTAMP |

### Constraints

- customer_id references Users(id).
- restaurant_id references Restaurants(id).
- A customer cannot add the same restaurant to favorites twice.
- UNIQUE(customer_id, restaurant_id).




