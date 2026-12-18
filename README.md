<h1 align="center">Euanthe Creative Studio</h1>

![Overview](__readme/images/overview.png)

![CI logo](https://codeinstitute.s3.amazonaws.com/fullstack/ci_logo_small.png)

* [Overview](#overview)
* [Purpose](#purpose)
* [User Experience Design](#user-experience-design)
    * [The Strategy Plane](#the-strategy-plane)
        * [Business Goals](#business-goals)
        * [Target Audience](#target-audience)
        * [Strategic Priorities](#strategic-priorities)
    * [The Scope Plane](#the-scope-plane)
    * [The Structure Plane](#the-structure-plane)
    * [The Skeleton Plane](#the-skeleton-plane)
       * [Wireframes](#wireframes)
       * [Database Design](#database-design)
       * [Security](#security)
    * [The Surface Plane](#the-surface-plane)
       * [Design](#design)
       * [Color Scheme](#color-scheme)
       * [Typography](#typography)
       * [Imagery](#imagery)
* [Agile Development](#agile-development)
    * [Epics](#epics)
    * [User Stories](#user-stories)
* [Business Model, SEO and Marketing](#business-model-seo-and-marketing)
    * [Business Model](#business-model)
    * [SEO](#seo)
    * [Marketing](#marketing)
* [Features and Future Development](#features-and-future-development)  
    * [Features](#features)
    * [Future Development](#future-development)
* [Technologies Used](#technologies-used)
* [Testing](#testing)
* [Deployment](#deployment)
    * [Version Control](#version-control)
    * [Heroku Deployment](#heroku-deployment)
    * [Run Locally](#run-locally)
    * [Fork Project](#fork-project)
* [Credits](#credits)
* [Acknowledgements](#acknowledgements)
* [Final Thoughts](#final-thoughts)

# Overview
EUANTHE Creative Studio is a digital art and creative design e-commerce website, designed and developed using Django, Python, HTML, CSS and JavaScript, inspired by a passion for digital creativity and visual expression. It offers customers the opportunity to explore a curated collection of digital illustrations and video content, organised into categories for easy browsing, with individual product pages featuring previews, descriptions, ratings and pricing. Users can search, filter and sort the media library, add digital products to their shopping bag and complete purchases through a secure checkout process. Registered customers can manage their profiles, view order histories and access their purchased downloads. In addition, the website showcases creative design services, allowing customers to submit enquiries and follow their progress, while customer testimonials, a contact form and newsletter subscription provide opportunities to engage with the studio and its work.

# Purpose
The purpose of EUANTHE Creative Studio is to establish an accessible online platform that brings together digital art sales and creative design services in one place. It aims to showcase and promote original digital artwork, illustrations and video content, providing customers with a convenient way to discover, purchase and download creative media. The website also enables individuals and businesses to explore design services, submit enquiries and communicate with the studio, while supporting customer engagement through testimonials, contact facilities and newsletter subscriptions. Ultimately, the project aims to strengthen EUANTHE's online presence, reach a wider audience and provide a user-friendly digital experience for both customers and the studio owner.

# User Experience Design

## The Strategy Plane

### Business Goals
EUANTHE Creative Studio aims to establish a professional online presence for the studio, showcasing and commercialising its original digital artwork and creative media while expanding its reach through online creative design services. The website seeks to attract a wider audience, create opportunities for digital sales, build lasting customer relationships and strengthen brand recognition through an engaging, accessible and user-friendly online experience.

### Target Audience
EUANTHE Creative Studio targets individuals who appreciate digital art, illustration and visual creativity, as well as customers looking for unique downloadable artwork and video content. It also caters to individuals and businesses seeking creative design services to support their personal or professional projects. The website is designed to serve both new visitors discovering the studio's work and returning customers who value convenient access to purchases, downloads and ongoing service enquiries.

### Strategic Priorities
EUANTHE Creative Studio prioritises creating an intuitive, accessible and responsive website that delivers a seamless experience across different devices. Key priorities include providing convenient digital product discovery and secure purchasing, simplifying access to customer accounts and downloads, and offering clear communication and service enquiry management. The website also focuses on building customer trust through transparent information, testimonials, privacy and security measures, while strengthening its online visibility through search engine optimisation (SEO).

## The Scope Plane
At the beginning of the EUANTHE Creative Studio project, I identified the essential features and functionality required to create a user-friendly digital art e-commerce platform that also offers creative design services. To manage the project scope, prioritise development and minimise scope creep within the available timeframe, I used the MoSCoW prioritisation method. This approach helped distinguish between essential features required for the minimum viable product and additional functionality that could be considered for future development. As the project progressed, requirements were reviewed and refined to reflect development decisions, technical considerations and the time available.

**Must Have**
- Customer registration, login and logout.
- Email verification and password recovery.
- Browse digital artwork and video content.
- Individual product pages with descriptions, previews and pricing.
- Product search, filtering and sorting.
- Shopping bag functionality, including adding and removing products.
- Promotional discount codes.
- Secure Stripe checkout for digital product purchases.
- Order confirmation and email notifications.
- Customer profile management.
- View order history and access purchased digital downloads.
- Product ratings and reviews.
- Customer testimonial submission.
- Frontend product management (add, edit and delete).
- Creative design services catalogue.
- Submit and manage creative service enquiries.
- Update enquiry status and progress.
- Upload completed work for customer downloads.
- Frontend management of creative design services.
- Testimonial moderation and management.
- Contact form and message management.
- Appropriate permissions for customers and the studio owner.
- Responsive design across desktop, tablet and mobile devices.

**Should Have**
- Dedicated About page.
- Frequently Asked Questions (FAQ) page.
- Privacy Policy.
- Newsletter subscription.
- Social media integration.
- Informative success, error and confirmation messages.
- Search engine optimisation (SEO).

**Could Have**
- Additional product discovery and filtering enhancements.
- Further promotional and marketing features.
- Additional customer engagement functionality.

**Won't Have**
- Online payment processing for creative design service enquiries.
- Customer wishlist or favourites functionality.
- Live chat support.
- Dedicated mobile application.
- Subscription-based access to digital content.
- Integration with external digital asset marketplaces.
- Customer CRUD functionality for testimonials.

## The Structure Plane
To illustrate the information architecture and navigation of EUANTHE Creative Studio, I created a combined flowchart using [Draw.io](https://draw.io/) to map the main customer journeys. The diagram provides a visual representation of how users navigate between website sections and interact with key functionality, including browsing and purchasing digital products, managing customer accounts, and submitting and tracking creative design service enquiries. The website uses a consistent navigation structure to help visitors access the main sections, including the Media Library, Services, About and Contact pages. Registered customers can access account-specific areas, including My Profile, My Orders, My Downloads and My Enquiries, through the account navigation. The studio owner has access to dedicated frontend management pages for overseeing products, services, enquiries and testimonials.
![Flow Chart](__readme/diagrams/flowchart.png)

## The Skeleton Plane
### Wireframes
Before developing the website, I created wireframes using [Marvel App](http://marvelapp.com/) to plan the layout and organisation of the main pages of EUANTHE Creative Studio. These wireframes provided a visual blueprint of the interface, helping me determine the placement of navigation elements, content sections, product cards, forms and interactive components. This planning stage helped establish a consistent and intuitive layout, consider the user experience and guide the subsequent development of the website.

<details>
<summary><strong>Home Page</strong></summary>

![Homepage Wireframe](__readme/wireframes/1-home.png)
</details>

<details>
<summary><strong>About Page</strong></summary>

![About Wireframe](__readme/wireframes/2-about.png)
</details>

<details>
<summary><strong>Contact Page</strong></summary>

![Contact Wireframe](__readme/wireframes/3-contact.png)
</details>

<details>
<summary><strong>Media Library Page</strong></summary>

![Media Wireframe](__readme/wireframes/4-media.png)
</details>

<details>
<summary><strong>Media Detail Page</strong></summary>

![Media Detail Wireframe](__readme/wireframes/5-media-details.png)
</details>

<details>
<summary><strong>Shopping Bag Page</strong></summary>

![Shopping Bag Wireframe](__readme/wireframes/6-bag.png)
</details>

<details>
<summary><strong>Services Page</strong></summary>

![Services Wireframe](__readme/wireframes/7-services.png)
</details>

<details>
<summary><strong>Service Detail Page</strong></summary>

![Service Detail Wireframe](__readme/wireframes/8-service-detail.png)
</details>

<details>
<summary><strong>Login Page</strong></summary>

![Login Wireframe](__readme/wireframes/9-login.png)
</details>

<details>
<summary><strong>Register Page</strong></summary>

![Register Wireframe](__readme/wireframes/10-register.png)
</details>

<details>
<summary><strong>FAQ Page</strong></summary>

![FAQ Wireframe](__readme/wireframes/11-FAQ.png)
</details>

<details>
<summary><strong>Privacy Policy Page</strong></summary>

![Privacy Policy Wireframe](__readme/wireframes/12-privacy-policy.png)
</details>

### Entity Relationship Diagram
To plan and document the database structure of EUANTHE Creative Studio, I created an Entity Relationship Diagram (ERD) using [Draw.io](https://draw.io/). The diagram illustrates the relationships between the database models, identifying their fields, primary keys (PKs), foreign keys (FKs) and relationship cardinalities. This provided a clear visual representation of how the website's data is organised and connected, helping to guide database development and ensure data relationships were structured consistently.

![ERD Diagram](__readme/diagrams/erd.png)

### Security
Security was an important consideration throughout the development of EUANTHE Creative Studio. Django's built-in security features and authentication system were used to help protect customer accounts, personal information and website functionality. The following security measures were implemented:

- **User Authentication**: Django Allauth provides user registration, login, logout, email verification and password reset functionality.
- **Password Security**: Django securely hashes user passwords rather than storing them as plain text. Built-in password validators help enforce password requirements.
- **Access Control**: Login requirements protect customer-only pages, while permission checks restrict owner-only management functionality.
- **Authorisation**: Customers can access their own profiles, orders, downloads and service enquiries. Owner-only actions, including managing products, services, enquiries and testimonials, are restricted to authorised users.
- **CSRF Protection**: Django's Cross-Site Request Forgery (CSRF) protection helps prevent unauthorised form submissions.
- **SQL Injection Protection**: Django's Object-Relational Mapper (ORM) is used for database queries, helping protect against SQL injection attacks.
- **Environment Variables**: Sensitive configuration values, including the Django secret key, database credentials, Cloudinary credentials and Stripe keys, are stored in environment variables rather than committed to the GitHub repository.
- **Production Settings**: Debug mode is disabled in the production environment to avoid exposing sensitive debugging information.
- **Secure File Storage**: Purchased digital products and completed service deliverables are stored using private storage, with access controlled through the website's download functionality.
- **Payment Security**: Stripe handles digital product checkout, so payment card details are processed by Stripe rather than stored directly in the website's database.

## The Surface Plane

### Design
The design of EUANTHE Creative Studio focuses on creating a clean, modern and visually engaging experience that reflects the studio's creative identity. A minimalist layout, clear navigation and consistent styling help visitors explore the website and access its features easily. The predominantly black-and-white design creates a simple and uncluttered appearance, allowing the digital artwork and creative content to remain the main focus. The website follows a responsive design approach, adapting to desktop, tablet and mobile screens. Consistent product cards, clearly structured forms, navigation elements and buttons help maintain a straightforward browsing, shopping and service enquiry experience across all devices.

### Color Scheme
The colour palette for EUANTHE Creative Studio uses a predominantly black-and-white combination to create a clean, minimal and contemporary appearance. Black is used for navigation elements, headings, buttons and borders, providing strong contrast and visual consistency throughout the website. White is used for the main content backgrounds, keeping the interface bright and uncluttered. Dark grey (#555555) is used for body text to maintain readability, while subtle grey tones provide visual separation where needed. A purple accent colour (#753D88) is used for the newsletter section, introducing a distinctive touch of colour while complementing the overall minimalist design.

![Color Scheme](__readme/images/color-scheme.png)

### Typography
EUANTHE Creative Studio uses Roboto, a clean and modern sans-serif typeface, to maintain readability and consistency throughout the website. The font is used across body text and interface elements, including forms, buttons and navigation. Different font weights help establish a clear visual hierarchy, distinguishing headings and important information from regular content. The website logo also uses contrasting font weights, with 'EUANTHE' displayed in bold and 'Creative Studio' in a regular weight, creating a distinctive brand identity.

![Typography](__readme/images/typography.png)

### Imagery
Imagery plays an important role in presenting the creative identity of EUANTHE Creative Studio and showcasing its digital content. The homepage features a prominent hero image that introduces the studio's creative work and establishes the visual style of the website. Digital illustrations and video previews are displayed throughout the Media Library and individual product detail pages, allowing visitors to explore the available content before making a purchase. The Services section also features service images and portfolio examples to illustrate the studio's creative offerings. Images are presented using responsive styling to maintain a consistent appearance across desktop, tablet and mobile devices.

![Imagery](__readme/images/imagery.jpg)

# Agile Development
EUANTHE Creative Studio was developed using Agile methodologies, with tasks organised and tracked through a GitHub Projects Kanban board. The project was divided into manageable user stories, grouped into epics to organise related functionality and development goals. Each user story includes acceptance criteria to define the expected functionality and establish clear conditions for completion. GitHub Issues were used to document individual requirements, track progress and organise development work. Labels helped categorise issues and identify priorities. The Kanban board provided an overview of the project's progress, with user stories moved through the relevant stages as development and testing progressed. This approach helped prioritise essential features, monitor completed work and identify outstanding tasks throughout the development process. For more details, you can view the [Agile Kanban Board](https://github.com/users/evapalatou/projects/7) and the [project repository](https://github.com/evapalatou/euanthe-creative-studio/).

![Kanban Board](__readme/images/kanban.png)

## Epics
**Epic 1: Viewing and Navigation**

This Epic focused on creating the main browsing experience for EUANTHE Creative Studio. The user stories covered the homepage, including its introduction, hero image and call-to-action, as well as the Media Library, product categories and individual product detail pages. They also addressed clear navigation between the main sections of the website and the visibility of the shopping bag total, helping visitors explore the available digital content and understand what the studio offers.

**Epic 2: Registration and User Accounts**

This Epic focused on providing customers with secure access to personalised accounts. The user stories covered account registration, email confirmation, login, logout and password recovery, alongside clear navigation through the My Account menu. They also included the development of the My Profile section, allowing registered customers to view and update their personal details.

**Epic 3: Sorting and Searching**

This Epic focused on improving product discovery within the Media Library. The user stories covered sorting digital products by price, newest and name, including within individual categories. They also included a search function that allows visitors to find products using their names or descriptions, with search results displaying the search term and number of matching products to make browsing more convenient.

**Epic 4: Purchasing and Checkout**

This Epic covered the complete digital product purchasing process, from adding items to the shopping bag through to completing checkout. The user stories included viewing and removing bag items, requiring customers to log in or register before purchasing, and processing card payments securely through Stripe. They also covered order confirmations and email notifications, as well as clear feedback when a payment fails. The payment failure requirement originally included both shop orders and service payments, but online payments for service enquiries were excluded from the final project scope.

**Epic 5: Orders and Downloads**

This Epic focused on giving customers access to their purchase history and purchased digital content. The user stories covered the My Orders section, where customers can review previous purchases, and My Downloads, where they can access their purchased files. They also established that downloads should only become available once payment has been successfully confirmed, helping protect the studio's digital products.

**Epic 6: Services and Enquiries**

This Epic extended the website beyond digital product sales by introducing creative design services and a service enquiry workflow. The user stories covered browsing available services, viewing their descriptions, deliverables, fixed prices and estimated delivery times, and submitting enquiries through registered customer accounts. They also included enquiry tracking, email notifications when enquiries are approved or declined, and the ability to withdraw or manage requests before approval. Customers can access completed work through their accounts once an enquiry is delivered. Although online service payments were originally planned, this functionality was excluded from the final project scope.

**Epic 7: Ratings and Testimonials**

This Epic focused on encouraging customer feedback and building trust in the studio's digital products and services. The user stories covered displaying average product ratings and approved testimonials, allowing customers to rate products they had purchased and submit written testimonials for moderation. The original requirement also proposed customer editing and deletion of their own testimonials. This was revised during development: customers can submit testimonials, while the studio owner manages their approval status and can permanently delete submissions through the frontend management area.

**Epic 8: Site Information, SEO and Marketing**

This Epic focused on providing visitors with useful information about the studio, supporting communication and improving the website's online visibility. The user stories covered the About, FAQ and Privacy Policy pages, a contact form and newsletter subscription functionality. They also included search engine optimisation requirements, such as descriptive page titles and metadata, a sitemap and robots.txt file, alongside a custom 404 error page. Social media visibility was also considered, including the planned Facebook Business Page link.

**Epic 9: Admin and Studio Management**

This Epic focused on providing the studio owner with the tools needed to manage the website through dedicated frontend management pages. The user stories covered adding and editing digital products, removing products from sale without affecting existing orders, approving or declining customer enquiries, updating enquiry statuses and progress, and uploading completed work for customers to download. They also included adding, editing and hiding creative design services, as well as approving or rejecting customer testimonials. Access to these management functions is restricted to the studio owner.

## User Stories
**Epic 1: Viewing and Navigation**
- As a site user, I want to be able to view the list of products and filter it by category, so that I can quickly find what interests me. (ID: 1)
- As a site user, I want to be able to view individual product details, so that I can see the price, description, rating and preview. (ID: 2)
- As a site user, I want to be able to understand what the studio offers from the home page, so that I can quickly reach the shop or the services. (ID: 3)
- As a site user, I want to be able to view an attractive homepage with a hero image, a clear introduction and a call to action button, so that I can understand what the application offers and easily access the shop. (ID: 4)
- As a site user, I want to be able to easily see the total of my bag at any time, so that I can avoid spending too much. (ID: 5)

**Epic 2: Registration and User Accounts**
- As a site user, I want to be able to easily register for an account, so that I can have a personal account and view my profile. (ID: 6)
- As a shopper, I want to be able to log in and out and see that I'm logged in, so that I can access my personal account and know my session state. (ID: 7)
- As a shopper, I want to be able to use a My Account menu, so that I can quickly reach my account areas. (ID: 8)
- As a shopper, I want to be able to recover my password if I forget it, so that I can regain access to my account. (ID: 9)
- As a site user, I want to be able to receive an email confirmation after registering, so that I can verify my registration was successful. (ID: 10)
- As a shopper, I want to be able to view and update My Profile, so that my details stay current. (ID: 11)

**Epic 3: Sorting and Searching**
- As a site user, I want to be able to sort products by price, newest or name, including within a category, so that I can find the best match quickly. (ID: 12)
- As a site user, I want to be able to search for products by name or description and see what I searched for and the number of results, so that I can quickly decide whether the item is available. (ID: 13)

**Epic 4: Purchasing and Checkout**
- As a site user, I want to be able to add a product to my bag, so that I can buy it. (ID: 14)
- As a site user, I want to be able to view my bag and remove items, so that I control what I buy. (ID: 15)
- As a site user, I want to be asked to log in or register at checkout, so that my purchase is linked to my account. (ID: 16)
- As a shopper, I want to be able to enter my card details through Stripe, which handles them securely, so that I can check out quickly and with confidence. (ID: 17)
- As a shopper, I want to be able to see an order confirmation after checkout and receive it by email, so that I can verify I haven't made a mistake and keep a record of my purchase. (ID: 18)
- As a shopper, I want to be able to see a clear message if my payment fails, for both shop orders and service payments, so that I know what went wrong and can try again. (ID: 19)

**Epic 5: Orders and Downloads**
- As a shopper, I want to be able to see My Orders, so that I can review my past purchases. (ID: 20)
- As a shopper, I want to be able to download my purchased files from My Downloads, so that I can use them. (ID: 21)
- As a shopper, I want to be able to access downloads only after payment is confirmed, so that my purchases are protected. (ID: 22)

**Epic 6: Services and Enquiries**
- As a site user, I want to be able to browse the services, so that I can see what the studio offers. (ID: 23)
- As a site user, I want to be able to view a service page with the work offered, deliverables, fixed price and estimated delivery time, so that I know what I would get. (ID: 24)
- As a site user, I want to be asked to log in or register when I start an enquiry, so that it is linked to my account. (ID: 25)
- As a shopper, I want to be able to submit an enquiry for a service, so that I can request a project. (ID: 26)
- As a shopper, I want to be able to track my enquiry status, payment status and project progress in My Enquiries, so that I know where it stands. (ID: 27)
- As a shopper, I want to be able to receive an email when my enquiry is approved or declined, so that I know what happens next. (ID: 28)
- As a shopper, I want to be able to pay the fixed service fee by card on the website once my enquiry is approved, separately from the shopping bag, so that the work can begin. (ID: 29)
- As a shopper, I want to be able to edit or withdraw my enquiry before it is approved, so that I stay in control. (ID: 30)
- As a shopper, I want to be able to download my completed work from my account when it is delivered, so that I can use it. (ID: 31)

**Epic 7: Ratings and Testimonials**
- As a site user, I want to be able to see a product's average star rating and read approved testimonials, so that I can judge its quality and trust the shop. (ID: 32)
- As a shopper, I want to be able to rate a product I purchased from 1 to 5 stars, so that I can share my opinion. (ID: 33)
- As a shopper, I want to be able to submit a written testimonial and be told it is awaiting approval, so that I know it was received. (ID: 34)
- As a shopper, I want to be able to edit or delete my own testimonial (an edited one goes back for approval), so that I stay in control of what I posted. (ID: 35)

**Epic 8: Site Information, SEO and Marketing**
- As a site user, I want to be able to read the About page, so that I can learn about the studio. (ID: 36)
- As a site user, I want to be able to send a message through a contact form, so that I can ask a question. (ID: 37)
- As a site user, I want to be able to subscribe to the newsletter from the footer, so that I hear about new work. (ID: 38)
- As a site user, I want to be able to find each page in search results by its clear title and description, so that I can tell what the page offers. (ID: 39)
- As a store owner, I want to be able to provide a sitemap and a robots.txt file, so that search engines can crawl the site correctly. (ID: 40)
- As a site user, I want to be able to see a helpful 404 page with a link back to the home page, so that I'm never stuck. (ID: 41)
- As a site user, I want to be able to find the studio's Facebook Business Page from the site, opening in a new tab, so that I can follow its updates. (ID: 42)
- As a site user, I want to be able to read the FAQ page, so that I can find answers about orders, downloads, services and payments without contacting the studio. (ID: 51)
- As a site user, I want to be able to read the Privacy Policy, so that I know how my personal data is used. (ID: 52)

**Epic 9: Admin and Studio Management**
- As a store owner, I want to be able to add a product, so that I can add new items to my store. (ID: 43)
- As a store owner, I want to be able to edit a product, so that I can change prices, descriptions, images and other details. (ID: 44)
- As a store owner, I want to be able to remove a product from sale, so that items no longer for sale are hidden but past orders stay intact. (ID: 45)
- As a store owner, I want to be able to approve or decline enquiries, so that I only take on suitable projects. (ID: 46)
- As a store owner, I want to be able to update the status and progress of an enquiry, so that shoppers stay informed. (ID: 47)
- As a store owner, I want to be able to upload delivered work to an enquiry, so that the shopper can download it. (ID: 48)
- As a store owner, I want to be able to add, edit and hide services, so that the offer stays current. (ID: 49)
- As a store owner, I want to be able to approve or reject testimonials, so that I control what shows. (ID: 50)

# Business Model, SEO and Marketing

## Business Model
EUANTHE Creative Studio operates through a hybrid e-commerce business model, combining B2C (Business-to-Consumer) and B2B (Business-to-Business) transactions. The B2C side targets individual customers who wish to purchase original digital artwork, illustrations and video content, while the B2B side also caters to businesses seeking creative design services for their professional needs. The website offers both digital products and services: customers can browse, purchase and download digital products, or explore the available design services and submit enquiries. Digital products are purchased through a single-payment model, where the transaction is completed through the online checkout. Design services follow an enquiry-based process, allowing customers to discuss their requirements and track the progress of their requests; online payments for these services are not currently implemented. This hybrid approach enables the studio to serve both individual consumers and business clients through digital product sales and personalised creative services.

## SEO
For EUANTHE Creative Studio, SEO was considered throughout development to improve the discoverability of the website and its digital artwork, illustrations, video content and creative design services. To support this, I added descriptive, page-specific meta titles and meta descriptions to communicate the content and purpose of individual pages to search engines. Relevant keywords were incorporated naturally into page descriptions to reflect the products and services offered by the studio and the search terms potential customers might use. I also considered the use of clear page headings, descriptive image alt text and meaningful page content to improve accessibility and help search engines understand the website's content. These SEO improvements were intended to strengthen the website's online visibility, make its content easier to discover and help attract visitors interested in digital art and creative design services. Files documenting my keyword research can be found in the [SEO folder](https://github.com/evapalatou/euanthe-creative-studio/tree/main/__readme/seo-research). I conducted keyword research using several tools and resources, including: [Google Keyword Planner](https://business.google.com/en-all/ad-tools/keyword-planner/), [Keyword Surfer Chrome Extension](https://chromewebstore.google.com/detail/keyword-surfer/bafijghppfhdpldihckdcadbcobikaca), [Search Volume Website](https://searchvolume.io/), [Google Trends](https://trends.google.com/trends/).

![Google Search Results 2026](__readme/seo-research/Google-Search-Results-2026.jpg)

To improve content I used questions from Content Challenge on CI learning platform:

**- What do your users need?**

Users need original digital artwork, high-quality illustrations, detailed product information, easy digital downloads, professional creative design services and reliable customer support.

**- What information and features can you provide to meet those needs?**

Provide detailed product and service descriptions, artwork previews, pricing, customer testimonials, product ratings, secure checkout, a contact form and an FAQ section.

**- How can you make the information easy to understand?**

Use clear headings, concise descriptions, organised product categories, high-quality images and videos, and straightforward navigation.

**- How can you demonstrate expertise, authoritativeness, and trustworthiness in your content?**

Showcase original digital artwork, explain the creative services offered, display genuine customer testimonials and ratings, provide clear contact information and publish a Privacy Policy.

**- Would there be other pages within your own site you could link to from your chosen page?**

Yes, link to the Media Library, individual product pages, creative services, About, FAQ, Contact and Privacy Policy pages.

**- Are there opportunities to link back to external websites that already rank highly on Google?**

Yes, link to reputable design resources, web development references and recognised accessibility organisations where they provide useful information to visitors.

**- How can you help users discover other relevant parts of your web application?**

Use clear navigation menus, search functionality, product categories, related products, service links and homepage sections that guide visitors towards relevant content.

## Marketing
I followed the same idea for marketing as with SEO and used questions from CI learning platform to help:

**- Who are your users?**

Users are individuals interested in original digital artwork, illustrations and videos, as well as businesses and individuals looking for professional creative design services.

**- Which online platforms would you find lots of your users?**

Users can be found through Google Search and social media platforms, particularly Instagram, Pinterest and Facebook, as well as Vimeo for video and motion design content.

**- Would your users use social media? If yes, which platforms do you think you would find them on?**

Yes, users would likely be active on Instagram, Pinterest and Facebook because of the visual nature of digital artwork and creative design. Vimeo would also be useful for showcasing videos and motion design projects.

**- What do your users need? Could you meet that need with useful content? If yes, how could you best deliver that content to them?**

Users need original artwork, detailed product information, easy digital downloads, safe payment options, reliable customer service and information about creative services. 1) Detailed product information will be included on each product detail page, with descriptions, previews and pricing. 2) Safe payment options will be provided through Stripe for artwork purchases, while contact details and the contact form will help ensure customer support. 3) Creative service information will be provided through service descriptions, deliverables, pricing and enquiry forms. 4) Useful content could include future blog posts, design tips, creative inspiration and information about digital artwork. 5) Social media updates would initially be managed by the studio owner, sharing new artwork, creative projects and videos. 6) Newsletter registration is visible on the Home page. A newsletter could keep customers informed about new artwork, releases, promotions and studio updates, encouraging engagement and repeat purchases.

**- Would your business run sales or offer discounts? How do you think your users would most like to hear about these offers?**

Yes, EUANTHE could offer occasional sales, discounts and promotional codes to encourage purchases. Users could hear about these offers through email newsletters, Instagram and Facebook posts, and website banners.

**- What are the goals of your business? Which marketing strategies would offer the best ways to meet those goals?**

The goals are to increase sales, build brand awareness, attract new customers and generate creative service enquiries. Effective strategies include SEO, content marketing, social media engagement and email marketing, with possible influencer collaborations in the future.

**- Would your business have a budget to spend on advertising? Or would it need to work with free or low-cost options to market itself?**

Initially, EUANTHE would focus on free or low-cost options such as SEO, organic social media and email marketing, with the owner managing promotional activities. A modest advertising budget could later support Instagram and Facebook promotions, paid campaigns and giveaways to encourage follower growth and engagement; Google Ads could also be considered to increase visibility for relevant search terms.

Facebook page was created during development and can be accessed following this link: [EUANTHE Facebook Page](https://www.facebook.com/euanthe.creative.studio/)

![Facebook Page](__readme/images/fb-business-page-1.png)

![Facebook Post](__readme/images/fb-business-page-2.png)

# Features and Future Development
## Features
EUANTHE Creative Studio includes a range of features designed to provide a user-friendly, accessible and engaging experience for visitors, registered customers and the studio owner. The following sections showcase the main features of the website through screenshots, illustrating its functionality, layout and user experience across different pages.

<details>
<summary><strong>Navigation</strong></summary>

![Navigation](__readme/features/1-navigation.png)
</details>

<details>
<summary><strong>Footer</strong></summary>

![Footer](__readme/features/2-footer.png)
</details>

<details>
<summary><strong>Toast</strong></summary>

![Toast](__readme/features/3-toast.png)
</details>

<details>
<summary><strong>Login</strong></summary>

![Login](__readme/features/4-login.png)
</details>

<details>
<summary><strong>Register</strong></summary>

![Register](__readme/features/5-register.png)
</details>

<details>
<summary><strong>Subscription Form</strong></summary>

![Subscription Form](__readme/features/6-subscription-form.png)
</details>

<details>
<summary><strong>Testimonials Slider</strong></summary>

![Testimonials Slider](__readme/features/7-testimonials-slider.png)
</details>

<details>
<summary><strong>Media Card</strong></summary>

![Media Card](__readme/features/8-media-card.png)
</details>

<details>
<summary><strong>Media Detail Card</strong></summary>

![Media Detail Card](__readme/features/9-media-detail-card.png)
</details>

<details>
<summary><strong>Service Card</strong></summary>

![Service Card](__readme/features/10-service-card.png)
</details>

<details>
<summary><strong>Service Detail Card</strong></summary>

![Service Detail Card](__readme/features/11-service-detail-card.png)
</details>

<details>
<summary><strong>Contact Form</strong></summary>

![Contact Form](__readme/features/12-contact-form.png)
</details>

<details>
<summary><strong>FAQ Page</strong></summary>

![FAQ Page](__readme/features/13-faq-page.png)
</details>

<details>
<summary><strong>My Account: My Enquiries</strong></summary>

![My Account: My Enquiries](__readme/features/14-my-enquiries.png)
</details>

<details>
<summary><strong>My Account: My Downloads</strong></summary>

![My Account: My Downloads](__readme/features/15-my-downloads.png)
</details>

<details>
<summary><strong>Testimonial Form</strong></summary>

![Testimonial Form](__readme/features/16-testimonial-form.png)
</details>

## Future Development
Due to the project deadline, some additional features could not be implemented within the development timeframe. These have been identified as potential future enhancements for EUANTHE Creative Studio:
- Service Payments: Integrate a secure online payment system to allow customers to pay for creative design services directly through the website.
- Customer Testimonials: Allow customers to edit or permanently delete their own submitted testimonials.
- Wishlist: Introduce a favourites feature so customers can save digital artwork and return to it later.
- Advanced Product Discovery: Expand search and filtering options to provide more ways to explore the digital media collection.

# Technologies Used
- HTML5 
- CSS3 
- JavaScript 
- Python 
- Django 
- Django Allauth 
- Bootstrap 
- Jinja 
- jQuery 
- PostgreSQL 
- Cloudinary 
- Heroku 
- Gunicorn 
- WhiteNoise 
- Stripe 

# Testing
I have included details of testing in a separate file [TESTING.md](https://github.com/evapalatou/euanthe-creative-studio/blob/main/TESTING.md)

# Deployment
## Version Control
EUANTHE Creative Studio was developed using Visual Studio Code on a local Mac environment. Git and GitHub were used for version control throughout the development process.
1. Create a repository on GitHub for the project.
2. Clone the repository to the local machine.
3. Open the project folder in Visual Studio Code.
4. Create and activate a Python virtual environment.
5. Install Django and the required project dependencies.
6. Configure the Django project, applications, database and environment variables.
7. Create a .gitignore file to exclude sensitive information and unnecessary files from version control.
8. Create a requirements.txt file containing the project's dependencies.
9. Create a Procfile to specify the Gunicorn web process for deployment.
10. Stage and commit changes using Git.
11. Push the committed changes to GitHub using git push origin main.

Git was used throughout development to maintain a history of changes, allowing individual features, improvements and bug fixes to be committed separately. The project was also organised using GitHub Projects. A Kanban board was created to manage epics, user stories, acceptance criteria and development progress throughout the project. View the [EUANTHE Creative Studio GitHub repository](https://github.com/evapalatou/euanthe-creative-studio).


## Heroku Deployment
EUANTHE Creative Studio is hosted on [Heroku](https://www.heroku.com/) and uses PostgreSQL as its production database. Cloudinary is used for media storage, WhiteNoise for static file serving and Gmail SMTP for email notifications. Gunicorn is used as the application server.

**Create and configure the Heroku application**

1. Log in to [Heroku](https://id.heroku.com/login) or create an account.
2. From the Heroku dashboard, select **New** and then **Create new app**.
3. Choose a unique application name and select the appropriate region.
4. Create the application.
5. Open the **Settings** tab and locate **Config Vars**.
6. Add the required environment variables:
   - `SECRET_KEY`
   - `DATABASE_URL`
   - `CLOUDINARY_CLOUD_NAME`
   - `CLOUDINARY_API_KEY`
   - `CLOUDINARY_API_SECRET`
   - `STRIPE_PUBLIC_KEY`
   - `STRIPE_SECRET_KEY`
   - `STRIPE_WH_SECRET`
   - `EMAIL_HOST_USER`
   - `EMAIL_HOST_PASS`
7. Configure the Python buildpack.
8. Ensure the Django production settings are configured, including `DEBUG=False` and the appropriate `ALLOWED_HOSTS`.
9. Ensure WhiteNoise is configured to serve static files.
10. Ensure the `Procfile` specifies the Gunicorn application process.

**Deploy the application**

1. Make sure the latest changes have been committed and pushed to GitHub.
2. Open the Heroku application dashboard.
3. Navigate to the **Deploy** tab.
4. Follow the configured manual deployment workflow.
5. Wait for the deployment to complete.
6. Open the deployed application and check that it loads correctly.
7. Test the main functionality, including navigation, product browsing, checkout, customer accounts and service enquiries.

The application is available at: [EUANTHE Creative Studio – Live Website](https://euanthe-creative-studio-49781093fde9.herokuapp.com/)


## Run Locally
To run EUANTHE Creative Studio locally, follow these steps:

1. Clone the repository:
   `git clone https://github.com/evapalatou/euanthe-creative-studio.git`
2. Navigate into the project directory:
   `cd euanthe-creative-studio`
3. Create a Python virtual environment:
   `python -m venv .venv`
4. Activate the virtual environment:
   **Mac / Linux:**
   `source .venv/bin/activate`
   **Windows:**
   `.venv\Scripts\activate`
5. Install the project dependencies:
   `pip install -r requirements.txt`
6. Create an `env.py` file in the project root and configure the required environment variables. Do not commit this file to GitHub.
7. Apply database migrations:
   `python manage.py migrate`
8. Collect static files:
   `python manage.py collectstatic --noinput`
9. Start the Django development server:
   `python manage.py runserver`
10. Open the following address in your browser:
    `http://127.0.0.1:8000/`


## Fork Project
To create your own copy of the EUANTHE Creative Studio repository:
1. Navigate to the [EUANTHE Creative Studio GitHub repository](https://github.com/evapalatou/euanthe-creative-studio).
2. Click the **Fork** button in the top-right corner of the repository page.
3. Select your GitHub account as the destination.
4. Choose a repository name and description if desired.
5. Click **Create fork**.

GitHub will create a copy of the EUANTHE Creative Studio repository under your account. You can then clone your fork to your local machine and make your own changes.

# Credits
- [Font Awesome](https://fontawesome.com/): Used to provide icons, including social media icons in the website footer.
- [Draw.io](https://app.diagrams.net/): Used to create the Entity Relationship Diagram (ERD) and project diagrams.
- [Marvel App](https://marvelapp.com/): Used to create the website wireframes and visualise the planned page layouts.
- [Google Fonts](https://fonts.google.com/): Used to source and implement the website typography.
- [Coolors](https://coolors.co/): Used to generate and explore colour palettes for the website's visual design.
- [Unsplash](https://unsplash.com/): Used as a source of royalty-free images for website imagery.
- [Magnific](https://www.magnific.com/): Used as inspiration and a resource for the website logo.
- [Favicon.io](https://favicon.io/): Used to generate the website favicon.
- [TermsFeed](https://app.termsfeed.com/): Used to generate the website Privacy Policy.
- [XML-Sitemaps](https://www.xml-sitemaps.com/): Used to generate the XML sitemap.
- [Mailchimp](https://mailchimp.com/): Used to support the website newsletter subscription functionality.
- [Tabley.online](https://tabley.online/): Used to generate tables for presenting search results and project information.
- [Google Keyword Planner](https://business.google.com/en-all/ad-tools/keyword-planner/): Used to research relevant keywords, search volumes and potential search terms for the website's SEO strategy.
- [Google Trends](https://trends.google.com/trends/): Used to explore search interest and identify trends in relevant keywords and topics.
- [Keyword Surfer (Chrome Extension)](https://chromewebstore.google.com/detail/keyword-surfer/bafijghppfhdpldihckdcadbcobikaca): Used to investigate keyword search volumes and related keyword suggestions directly within Google search results.
- [SearchVolume.io](https://searchvolume.io/): Used to research keyword search volumes and identify additional keyword opportunities.

# Acknowledgements
I would like to express my sincere gratitude to everyone who supported and encouraged me throughout my journey with the Code Institute and the development of EUANTHE Creative Studio.

- [Rory Patrick Sheridan](https://github.com/Ri-Dearg) – Code Institute Mentor: A special thank you for his valuable feedback, guidance and encouragement throughout the course, as well as for keeping helpful notes and providing direction.
- Code Institute Team: Thank you for your patience, knowledge and continued support, particularly when I encountered challenges or needed help finding a solution.
- Code Institute Slack Community: My appreciation goes to everyone in the Slack community who generously shared their knowledge, answered questions and offered support. The willingness to help one another made a real difference.
- My Family: My biggest thank you goes to my family for their understanding, patience and encouragement throughout this demanding period. Balancing studies, personal commitments and the development of my biggest project so far would not have been possible without their support.
- My Partner: An especially heartfelt thank you to my partner for the endless patience, understanding and continuous encouragement, particularly during the many late nights and long hours spent studying and working on this project. Thank you also for encouraging me to take the leap and enrol in this course in the first place.

# Final Thoughts
Completing the Code Institute course and bringing EUANTHE Creative Studio to life has been an incredibly rewarding journey. It has challenged me, pushed me beyond my comfort zone and allowed me to acquire valuable knowledge and practical skills, particularly in full-stack development and e-commerce. This project represents much more than a course requirement. It is the first step towards turning my ideas and vision for euanthe.co into a real business. Having gained the knowledge, confidence and experience to design, develop and manage an e-commerce platform, I feel excited about what lies ahead and the possibilities of building something of my own. I am grateful for everything I have learned, for everyone who supported me along the way and for the opportunity to turn a vision into something tangible. Feeling truly blessed, proud of how far I have come and excited for what the future holds.





