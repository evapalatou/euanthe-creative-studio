<h1 align="center">Euanthe Creative Studio</h1>

<!--![Overview](readme/overview.png) App Image here-->

![CI logo](https://codeinstitute.s3.amazonaws.com/fullstack/ci_logo_small.png)

* [Overview](#overview)
* [Purpose](#purpose)
* [User Experience Design](#user-experience-design)
    * [The Strategy Plane](#the-strategy-plane)
        * [Site Goals](#site-goals)
        * [Agile Planning](#agile-planning)
            * [Epics](#epics)
            * [User Stories](#user-stories)
    * [The Scope Plane](#the-scope-plane)
    * [The Structure Plane](#the-structure-plane)
       * [Features](#features)
       * [Future Enhancements](#future-enhancements)
    * [The Skeleton Plane](#the-skeleton-plane)
       * [Wireframes](#wireframes)
       * [Database Design](#database-design)
       * [Security](#security)
    * [The Surface Plane](#the-surface-plane)
       * [Design](#design)
       * [Color Scheme](#color-scheme)
       * [Typography](#typography)
       * [Imagery](#imagery)
   * [Technologies Used](#technologies-used)
   * [Manual Testing](#manual-testing)
       * [Fixed Bugs](#fixed-bugs)
       * [Unfixed Errors](#unfixed-errors)
   * [Deployment](#deployment)
       * [Version Control](#version-control)
       * [Heroku Deployment](#heroku-deployment)
       * [Run Locally](#run-locally)
       * [Fork Project](#fork-project)
   * [Credits](#credits)

# Overview

# Purpose

# User Experience Design

## The Strategy Plane

### Site Goals

### Agile Planning
<!--![Kanban Board](readme/kanban-board.png)-->

### User Stories: <!--[Car Rental Kanban Board](https://github.com/users/evapalatou/projects/4)-->

**Epic 1: Viewing and Navigation**
1. As a site user, I want to be able to view a list of products so that I can select some to purchase. (M)
2. As a site user, I want to be able to view a specific category so that I can quickly find what interests me. (M)
3. As a site user, I want to be able to view individual product details so that I can see the price, description, rating, preview and licence terms. (M)
4. As a site user, I want to be able to understand what the studio offers from the home page so that I can quickly reach the shop or services. (M)
5. As a site user, I want to be able to easily see the total of my bag at any time so that I can avoid spending too much. (M)

**Epic 2: Registration and User Accounts**
6. As a site user, I want to be able to easily register for an account so that I can have a personal account and view my profile. (M)
7. As a shopper, I want to be able to easily log in and out so that I can access my personal account information. (M)
8. As a shopper, I want to be able to see that I'm logged in so that I know my session state. (M)
9. As a shopper, I want to be able to recover my password if I forget it so that I can regain access to my account. (S)
10. As a site user, I want to be able to receive an email confirmation after registering so that I can verify my registration was successful. (C)
11. As a shopper, I want to be able to view and update My Profile so that my details stay current. (S)

**Epic 3: Sorting and Searching**
12. As a site user, I want to be able to sort products by price, newest or name, including within a category, so that I can find the best match quickly. (C)
13. As a site user, I want to be able to search for products by name or description so that I can find a specific item. (S)
14. As a site user, I want to be able to see what I searched for and the number of results so that I can quickly decide whether the item is available. (C)

**Epic 4: Purchasing and Checkout**
15. As a site user, I want to be able to add a product to my bag so that I can buy it. (M)
16. As a site user, I want to be able to view my bag and remove items so that I control what I buy. (M)
17. As a site user, I want to be asked to log in or register at checkout so that my purchase is linked to my account. (M)
18. As a shopper, I want to be able to easily enter my card details through Stripe so that I can check out quickly. (M)
19. As a shopper, I want my card details to be handled securely by Stripe so that I can pay with confidence. (M)
20. As a shopper, I want to be able to see an order confirmation after checkout so that I can verify I haven't made a mistake. (M)
21. As a shopper, I want to be able to receive an email confirmation after checkout so that I have a record of what I bought. (M)

**Epic 5: Orders and Downloads**
22. As a shopper, I want to be able to see My Orders so that I can review my past purchases. (M)
23. As a shopper, I want to be able to download my purchased files from My Downloads so that I can use them. (M)
24. As a shopper, I want to be able to access downloads only after payment is confirmed so that my purchases are protected. (M)

**Epic 6: Services and Enquiries**
25. As a site user, I want to be able to browse the services so that I can see what the studio offers. (M)
26. As a site user, I want to be able to view a service page with deliverables, fixed price and delivery time so that I know what I would get. (M)
27. As a shopper, I want to be able to submit an enquiry so that I can request a project. (M)
28. As a shopper, I want to be able to track my enquiry, payment status and progress in My Enquiries so that I know where it stands. (M)
29. As a shopper, I want to be able to pay the fixed fee by card once my enquiry is approved so that the work can begin. (M)
30. As a shopper, I want to be able to edit or withdraw my enquiry before it is approved so that I stay in control. (C)
31. As a shopper, I want to be able to download my completed work from my account so that I can use it. (S)

**Epic 7: Reviews**
32. As a site user, I want to be able to read reviews so that I can trust the shop. (S)
33. As a shopper, I want to be able to write a review of a product I bought so that I can share my opinion. (S)
34. As a shopper, I want to be able to edit or delete my own review so that I stay in control of what I posted. (S)

**Epic 8: Site Information**
35. As a site user, I want to be able to read the About page so that I can learn about the studio. (C)
36. As a site user, I want to be able to send a message through a contact form so that I can ask a question. (C)

**Epic 9: Admin and Studio Management**
37. As a store owner, I want to be able to add a product so that I can add new items to my store. (M)
38. As a store owner, I want to be able to edit a product so that I can change prices, descriptions, images and other details. (M)
39. As a store owner, I want to be able to delete a product so that I can remove items that are no longer for sale. (M)
40. As a store owner, I want to be able to approve or decline enquiries and update their status and progress so that customers stay informed. (M)
41. As a store owner, I want to be able to upload delivered work to an enquiry so that the shopper can download it. (S)
42. As a store owner, I want to be able to add, edit and delete services so that the offer stays current. (S)
43. As a store owner, I want to be able to approve or reject reviews so that I control what shows. (S)

## The Scope Plane

## The Structure Plane
### Flow Chart
<!--To help with the website I created a flowchart using [Draw.io](https://draw.io/)
![Flow Chart](readme/flow-chart.png)-->

### Features
<!--<details>
<summary><strong>Navigation & Footer</strong></summary>
The navigation bar displays the ELITE RIDES logo and website name, which also serves as a link to the homepage. It provides access to the main sections of the website. Visitors who are not logged in can access the Register and Login options. Once logged in, customers can access their account features, including My Bookings, and the Logout option. Additional management links are available to staff users. The footer displays © 2026 Evanthia Palatou, followed by links to LinkedIn and GitHub, represented by social media icons.

![Navigation](readme/feature-1.png) 
![Footer](readme/feature-2.png) 
</details>-->

### Future Enhancements

## The Skeleton Plane

### Wireframes
<!--To create the following wireframes I used [Marvel App](http://marvelapp.com/)-->

<!--Homepage
![Homepage Wireframe](wireframes/1-home.png)-->

### Database Design
<!--![ERD Diagram](readme/car-rental-erd.png)-->

### Security

## The Surface Plane

### Design

### Color Scheme

### Typography

### Imagery

## Technologies Used
### Core Technologies

### Additional Technologies and Services

### Development Tools and Resources

## Testing
<!--I have included details of testing in a separate file [TESTING.md](https://github.com/evapalatou/car-rental-app/blob/main/TESTING.md)-->

### Fixed Bugs
<!--
| Bug / Issue | Cause | Solution |
|---|---|---|
| Password Reset Email Connection Error | The password reset functionality initially used the local SMTP configuration, resulting in `ConnectionRefusedError: [Errno 61] Connection refused`. | Configured the email backend appropriately during development, initially using Django's console email backend. Later configured Gmail SMTP to support sending emails. |-->

### Unfixed Errors

## Deployment

### Version Control

### Heroku Deployment

### Run Locally

### Fork Project

## Credits
Special thanks to:
- my Code Institute mentor [Dick Vlaanderen](https://www.linkedin.com/in/dick-vlaanderen/) for his valuable feedback.
- Code Institute online community for support and accommodations.
