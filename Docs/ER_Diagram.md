
```mermaid
erDiagram

    USER {
        int id PK
        string username
        string email
        string password
        string first_name
        string last_name
        string profile_picture
        string cover_picture
        text bio
        datetime date_joined
    }

    POST {
        int id PK
        int user_id FK
        text content
        string image
        datetime created_at
        datetime updated_at
    }

    COMMENT {
        int id PK
        int post_id FK
        int user_id FK
        text content
        datetime created_at
    }

    LIKE {
        int id PK
        int post_id FK
        int user_id FK
        datetime created_at
    }

    FRIEND_REQUEST {
        int id PK
        int sender_id FK
        int receiver_id FK
        string status
        datetime created_at
    }

    FRIENDSHIP {
        int id PK
        int user1_id FK
        int user2_id FK
        datetime created_at
    }

    CONVERSATION {
        int id PK
        datetime created_at
    }

    CONVERSATION_PARTICIPANT {
        int id PK
        int conversation_id FK
        int user_id FK
    }

    MESSAGE {
        int id PK
        int conversation_id FK
        int sender_id FK
        text content
        datetime created_at
        datetime read_at
    }

    NOTIFICATION {
        int id PK
        int user_id FK
        int actor_id FK
        string notification_type
        int related_post_id FK
        boolean is_read
        datetime created_at
    }

    MARKETPLACE_LISTING {
        int id PK
        int seller_id FK
        string title
        text description
        decimal price
        string image
        string status
        datetime created_at
    }

    REPORT {
        int id PK
        int reporter_id FK
        int post_id FK
        int listing_id FK
        text reason
        string status
        datetime created_at
    }

    %% User and Posts
    USER ||--o{ POST : creates

    %% Comments
    USER ||--o{ COMMENT : writes
    POST ||--o{ COMMENT : receives

    %% Likes
    USER ||--o{ LIKE : gives
    POST ||--o{ LIKE : receives

    %% Friend Requests
    USER ||--o{ FRIEND_REQUEST : sends
    USER ||--o{ FRIEND_REQUEST : receives

    %% Friendships
    USER ||--o{ FRIENDSHIP : user1
    USER ||--o{ FRIENDSHIP : user2

    %% Messaging
    CONVERSATION ||--o{ CONVERSATION_PARTICIPANT : contains
    USER ||--o{ CONVERSATION_PARTICIPANT : joins

    CONVERSATION ||--o{ MESSAGE : contains
    USER ||--o{ MESSAGE : sends

    %% Notifications
    USER ||--o{ NOTIFICATION : receives
    USER ||--o{ NOTIFICATION : triggers

    %% Marketplace
    USER ||--o{ MARKETPLACE_LISTING : creates

    %% Reports
    USER ||--o{ REPORT : submits
    POST ||--o{ REPORT : receives
    MARKETPLACE_LISTING ||--o{ REPORT : receives
```
