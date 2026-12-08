
flowchart TD

    A([Start]) --> B[Open Website]
    B --> C{Select User Role}

    C --> D[Super Admin]
    C --> E[Restaurant Admin]
    C --> F[Customer]

    D --> D1[Login]
    D1 --> D2[Admin Dashboard]
    D2 --> D3[Manage Cities and Users]
    D2 --> D4[Review Restaurants]
    D2 --> D5[View Payments]
    D4 --> D6{Approve Restaurant?}
    D6 -->|Yes| D7[Publish Restaurant]
    D6 -->|No| D8[Reject with Reason]

    E --> E1[Register]
    E1 --> E2[One-Time Payment]
    E2 --> E3{Payment Successful?}
    E3 -->|No| E4[Retry Payment]
    E4 --> E2
    E3 -->|Yes| E5[Activate Admin Account]
    E5 --> E6[Create Restaurant Profile]
    E6 --> E7[Add Menu and Prices]
    E7 --> E8[Submit for Approval]
    E8 --> D4

    F --> F1[Select City]
    F1 --> F2[Enter Budget]
    F2 --> F3[Find Restaurants]
    F3 --> F4[Select Restaurant]
    F4 --> F5[Explore Menu]
    F5 --> F6[Select Food and Quantity]
    F6 --> F7[Calculate Total]
    F7 --> F8{Within Budget?}
    F8 -->|Yes| F9[Show Final Bill]
    F8 -->|No| F10[Modify Food Selection]
    F10 --> F6

    D7 --> F3




















flowchart TD
    A[Customer or Admin] --> B[Frontend Website]
    B --> C[Django Backend]
    C --> D{Process Request}

    D -->|Login| E[Authentication]
    D -->|Restaurant Search| F[Restaurant Filtering]
    D -->|Menu Update| G[Menu Management]
    D -->|Payment| H[Payment Verification]

    E --> I[(PostgreSQL)]
    F --> I
    G --> I
    H --> J[Razorpay Gateway]
    J --> K[Payment Webhook]
    K --> C

    I --> L[Return Data]
    L --> C
    C --> B
    B --> M[Display Result]
