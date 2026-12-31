# Facebook Clone – User Stories

## 1. Introduction

This document defines the user stories for the Facebook Clone project.

The user stories describe the functionalities from the perspective of users and help identify the features that need to be implemented.

The project focuses on developing a responsive social networking application that allows users to connect with friends, share posts, interact with content, and communicate with each other.

---

## 2. User Stories

### 2.1 Authentication

| ID   | User Story |

| US01 | As a new user, I want to register using my name, email, and password so that I can create an account. |
| US02 | As a registered user, I want to log in using my credentials so that I can access my account. |
| US03 | As a logged-in user, I want to log out so that my account remains secure. |
| US04 | As a user, I want to reset my password so that I can regain access if I forget it. |

### 2.2 User Profile

| ID   | User Story |

| US05 | As a user, I want to view my profile so that I can see my personal information and posts. |
| US06 | As a user, I want to update my profile information so that my details remain up to date. |
| US07 | As a user, I want to upload a profile picture and cover photo so that I can personalize my profile. |

### 2.3 News Feed and Posts

| ID   | User Story |

| US08 | As a logged-in user, I want to view posts from my friends so that I can stay updated with their activities. |
| US09 | As a user, I want to create text and image posts so that I can share updates with friends. |
| US10 | As a user, I want to edit or delete my own posts so that I can manage the content I share. |
| US11 | As a user, I want to like posts so that I can express my appreciation. |
| US12 | As a user, I want to comment on posts so that I can interact with other users. |
| US13 | As a user, I want to share posts so that I can share interesting content with friends. |

### 2.4 Friends and Connections

| ID   | User Story |

| US14 | As a user, I want to search for other users so that I can find people I know. |
| US15 | As a user, I want to send friend requests so that I can connect with other users. |
| US16 | As a user, I want to accept or reject friend requests so that I can manage my connections. |
| US17 | As a user, I want to view my friends list so that I can see my connections. |
| US18 | As a user, I want to remove a friend so that I can manage my friends list. |

### 2.5 Messaging

| ID   | User Story |

| US19 | As a user, I want to send messages to my friends so that I can communicate privately. |
| US20 | As a user, I want to view my previous conversations so that I can access earlier messages. |

### 2.6 Safety and Reporting

| ID   | User Story |

| US21 | As a user, I want to report suspicious posts so that inappropriate or fraudulent content can be reviewed. |
| US22 | As a user, I want to report suspicious Marketplace listings so that potentially fraudulent listings can be flagged. |
| US23 | As a user, I want to hide irrelevant posts so that I can improve my feed experience. |

### 2.7 Marketplace

| ID   | User Story |

| US24 | As a user, I want to create Marketplace listings so that I can advertise items for sale. |
| US25 | As a user, I want to browse Marketplace listings so that I can discover items available for purchase. |

---

## 3. Acceptance Criteria

### 3.1 Authentication

- A new user can register with valid details.
- Duplicate email registration is prevented.
- A registered user can log in with correct credentials.
- Invalid credentials display an appropriate error.
- A logged-in user can log out.

### 3.2 User Profile

- A user can view their profile.
- A user can update their profile information.
- Users cannot modify another user's profile.

### 3.3 Posts and News Feed

- A logged-in user can create a text post.
- A user can upload an image with a post.
- A user can edit and delete only their own posts.
- The news feed displays posts from friends.
- Users can like and comment on posts.

### 3.4 Friends

- Users can search for other registered users.
- A user can send a friend request.
- The receiver can accept or reject a request.
- Accepted connections appear in the friends list.

### 3.5 Safety

- A user can report a suspicious post.
- A report is stored for review.
- Users must be authenticated to report a post.
