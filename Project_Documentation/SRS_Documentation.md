
# Software Requirements Specification (SRS)

## 1. Introduction

### 1.1 Purpose
The purpose of this project is to develop a
multi-restaurant food discovery platform.

The platform allows restaurant owners to manage
their restaurant profiles and menus.

Customers can discover restaurants based on
city and budget and calculate their food expenses.

### 1.2 Scope
The website will provide:

- Multiple restaurant registrations.
- City-wise restaurant listings.
- Restaurant menu management.
- Food price management.
- Budget-based restaurant filtering.
- Food selection and cart calculation.
- One-time restaurant registration payment.
- Super Admin management.

## 2. User Types

### 2.1 Super Admin
- Login to Super Admin dashboard.
- View all registered restaurants.
- Approve or reject restaurants.
- Manage restaurant owners.
- Manage cities.
- View registration payments.
- Suspend accounts if required.

### 2.2 Restaurant Admin
- Register an account.
- Complete one-time registration payment.
- Create restaurant profile.
- Upload restaurant logo and photos.
- Add food categories.
- Add food items.
- Update food prices.
- Edit or delete menu items.
- Manage food availability.

### 2.3 Customer
- Open the website.
- Select city.
- Enter available budget.
- Search restaurants.
- View restaurant details.
- Explore food menus.
- Select food items.
- Increase or decrease quantity.
- View total amount.
- View remaining budget.

## 3. Functional Requirements

### FR-01: User Authentication
The system shall provide secure registration,
login and logout functionality.

### FR-02: Restaurant Registration
The system shall allow restaurant owners
to register their accounts.

### FR-03: Payment Verification
The system shall verify the one-time
registration payment before account activation.

### FR-04: Restaurant Profile
Restaurant owners shall be able to create
and update their restaurant profiles.

### FR-05: Menu Management
Restaurant owners shall be able to add,
edit and delete food items.

### FR-06: Price Management
Restaurant owners shall be able to update
food prices and availability.

### FR-07: City Filtering
Customers shall be able to find restaurants
based on selected cities.

### FR-08: Budget Filtering
Customers shall be able to find suitable
restaurants and food options within their budget.

### FR-09: Food Selection
Customers shall be able to select food items
and manage their quantities.

### FR-10: Total Calculation
The system shall automatically calculate
the total amount of selected food items.

### FR-11: Restaurant Approval
The Super Admin shall approve restaurant
profiles before public listing.

## 4. Non-Functional Requirements

### 4.1 Performance
The website should load pages quickly.

### 4.2 Security
Passwords must be securely hashed.
Payment verification must happen on the server.
Users must access only authorized dashboards.

### 4.3 Usability
The website should be simple and easy to use.

### 4.4 Responsiveness
The website should work on:
- Desktop
- Laptop
- Tablet
- Mobile

### 4.5 Scalability
The system should support multiple cities
and multiple restaurants.

## 5. Business Rules

1. Every restaurant must have an owner.
2. Every restaurant belongs to a city.
3. Every menu category belongs to a restaurant.
4. Every food item belongs to a menu category.
5. Only approved restaurants appear publicly.
6. Only verified paid restaurant accounts
   can access restaurant management.
7. Unavailable food items cannot be selected.
8. Total amount must be calculated using
   current verified menu prices.

## 6. Project Limitations (MVP)

- No delivery service in the first version.
- No online food ordering in the first version.
- No multi-restaurant cart.
- Restaurant prices depend on owner updates.
- Initial restaurant data will be limited
  to selected cities.

## 7. Future Enhancements

- Online food ordering.
- Online customer payments.
- Restaurant ratings and reviews.
- Location-based restaurant discovery.
- Food recommendations.
- Offers and discounts.
