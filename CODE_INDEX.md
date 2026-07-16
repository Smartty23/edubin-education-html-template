# NIMTA Abuja Website - Code Index

**Project:** NAOWA Institute of Management and Technology (NIMTA) Abuja  
**Type:** Educational HTML Template  
**Last Updated:** July 15, 2026

---

## 📁 Project Structure Overview

```
edubin-education-html-template/
├── HTML Pages (14 files)
├── css/ (Stylesheets)
├── js/ (JavaScript files)
├── images/ (Image assets)
├── fonts/ (Web fonts)
├── tools/ (Utility scripts)
├── .codex/ (IDE configuration)
└── .qodo/ (Workflow automation)
```

---

## 🌐 HTML Pages

### Main Pages

#### 1. **index.html** - Homepage
- **Purpose:** Main landing page with hero slider
- **Key Sections:**
  - Slider (3 slides) - Hero section with enrollment CTAs
  - Category/Program Highlights - 3 program benefits cards
  - About section with upcoming events
  - Apply section (Batch enrollment + Scholarship)
  - ~~Course section~~ (REMOVED)
  - Video feature section
  - Teachers showcase
  - News/blog section
  - Testimonials
  - Counter statistics
  - Partner logos
- **Modified:** Courses summary section removed (July 15, 2026)

#### 2. **about.html** - About Us Page
- **Purpose:** Organization information
- **Key Sections:**
  - Page banner
  - About NIMTA introduction
  - Mission, Vision, Core Strategic Pillars (3 cards)
  - Counter statistics (enrollment, courses, certifications, teachers)
  - Featured teachers grid (8 teachers)
  - Testimonials slider (3 testimonials)
  - Partner logos

#### 3. **courses.html** - Courses Listing
- **Purpose:** Display all available courses
- **Expected Content:**
  - Course catalog
  - Course categories (Digital Awareness, IT Essentials, Web Design, Python Programming)
  - Course details with instructors

#### 4. **teachers.html** - Teachers/Instructors Page
- **Purpose:** Showcase teaching staff
- **Expected Content:**
  - Teacher profiles
  - Qualifications
  - Specializations

#### 5. **teachers-singel.html** - Individual Teacher Profile
- **Purpose:** Detailed teacher bio page

---

### Blog Pages

#### 6. **blog.html** - Blog Listing
- **Purpose:** Community updates and news
- **Key Sections:**
  - Blog post cards (2 main posts):
    - "Bridging the Tech Gap: Why Cisco Certification Matters"
    - "From Sketching to Sewing: The 3-Month Fashion Evolution"
  - Sidebar with search, categories, popular posts
  - Pagination

#### 7. **blog-singel.html** - Blog Post Detail (Version 1)
#### 8. **blog-singel-1.html** - Blog Post Detail (Version 2)
#### 9. **blog-singel-2.html** - Blog Post Detail (Version 3)

---

### Events Pages

#### 10. **events.html** - Events Listing
- **Purpose:** Display upcoming and past events
- **Expected Content:**
  - Batch orientation
  - Tech exhibitions
  - Workshops

#### 11. **events-singel.html** - Event Details
- **Purpose:** Detailed event information page

---

### Shop Pages

#### 12. **shop.html** - Shop/Store Page
- **Purpose:** E-commerce or merchandise section
- **Expected Content:**
  - Product listings
  - Shopping cart functionality

---

### Contact Pages

#### 13. **contact.html** - Contact Page (Version 1)
- **Purpose:** Contact form and information
- **Key Sections:**
  - Contact form (name, email, subject, phone, message)
  - Contact information:
    - Address: Mambilla Barrack Asokoro, Abuja, Nigeria
    - Phone: +3 123 456 789, +1 222 345 342
    - Email: enroll@nimta.org
  - Google Maps integration
  - Opening hours: Monday to Saturday - 8 AM to 5 PM

#### 14. **contact-2.html** - Contact Page (Version 2)
- **Purpose:** Alternative contact page layout

---

## 🎨 CSS Files (css/ directory)

| File | Purpose |
|------|---------|
| **bootstrap.min.css** | Bootstrap framework for responsive grid and components |
| **style.css** | Main custom stylesheet for NIMTA branding and layout |
| **default.css** | Base/reset styles and defaults |
| **responsive.css** | Media queries for mobile/tablet responsiveness |
| **animate.css** | CSS animations for page elements |
| **slick.css** | Slick slider carousel styles |
| **nice-select.css** | Custom dropdown select styling |
| **jquery.nice-number.min.css** | Number input styling |
| **magnific-popup.css** | Lightbox/modal popup styles |
| **font-awesome.min.css** | Icon font stylesheet |

---

## 📜 JavaScript Files (js/ directory)

### Core Libraries
- **jquery-1.12.4.min.js** - jQuery library
- **modernizr-3.6.0.min.js** - Feature detection
- **bootstrap.min.js** - Bootstrap components

### Plugins
- **slick.min.js** - Carousel/slider functionality
- **jquery.magnific-popup.min.js** - Lightbox popups
- **jquery.counterup.min.js** - Animated counters
- **waypoints.min.js** - Scroll-triggered animations
- **jquery.nice-select.min.js** - Custom select dropdowns
- **jquery.nice-number.min.js** - Number input controls
- **jquery.countdown.min.js** - Countdown timer

### Forms & Validation
- **validator.min.js** - Form validation
- **ajax-contact.js** - AJAX contact form submission

### Custom Scripts
- **main.js** - Main site functionality
- **map-script.js** - Google Maps integration

---

## 🖼️ Images Directory Structure

```
images/
├── about/
│   ├── about-2.jpg (About page main image)
│   └── bg-1.png (Background graphic)
├── all-icon/ (Feature icons)
│   ├── book.png, call.png, email.png, map.png
│   ├── ctg-1.png, ctg-2.png, ctg-3.png (Category icons)
│   ├── expert.png, man.png, support.png
│   └── f-1.png, f-2.png, f-3.png (Feature icons)
├── blog/
│   ├── b-1.jpg, b-2.jpg (Blog post images)
│   └── blog-post/ (bp-1.jpg, bp-2.jpg)
├── category/ (ctg-1 to ctg-6.jpg)
├── course/
│   ├── cu-1.jpg to cu-5.jpg (Course thumbnails)
│   └── teacher/ (t-1.jpg to t-5.jpg - Course instructor photos)
├── slider/ (s-1.jpg, s-2.jpg, s-3.jpg - Hero slider images)
├── teachers/ (t-1.jpg to t-8.jpg - Teacher profile photos)
├── testimonial/ (t-1.jpg to t-3.jpg)
├── news/ (n-1.jpg - News/blog images)
├── patnar-logo/ (p-1 to p-4.png - Partner logos)
├── logo.png (Main NIMTA logo)
├── logo-2.png (Footer logo - light version)
├── favicon.png (Browser tab icon)
├── bg-1.jpg, bg-2.jpg, bg-3.jpg (Section backgrounds)
└── page-banner-*.jpg (Page header banners)
```

---

## 🔤 Fonts Directory

**Font Awesome Web Fonts:**
- fontawesome-webfont3e6e.eot
- fontawesome-webfont3e6e.svg
- fontawesome-webfont3e6e.ttf
- fontawesome-webfont3e6e.woff
- fontawesome-webfont3e6e.woff2
- fontawesome-webfontd41d.eot

---

## 🎓 Course Programs (Referenced in Site)

### 6-Week Tech Tracks
1. **Get Connected (Digital Awareness)**
   - Link: courses.html#digital-awareness
   - Image: cu-1.jpg
   - Instructor: t-1.jpg

2. **IT Essentials**
   - Link: courses.html#it-essentials
   - Image: cu-2.jpg
   - Instructor: t-2.jpg

3. **Web Design & Development**
   - Link: courses.html#web-design
   - Image: cu-3.jpg
   - Instructor: t-3.jpg

4. **Python Programming**
   - Link: courses.html#python-programming
   - Image: cu-4.jpg
   - Instructor: t-4.jpg

5. **Cybersecurity Fundamentals**
   - Link: courses.html#cybersecurity
   - Image: cu-5.jpg
   - Instructor: t-5.jpg

### 3-Month Vocational Track
- Fashion Design (mentioned in content)

---

## 🔧 Common Page Components

### Header Structure (All Pages)
1. **Header Top Bar**
   - Location: Mambilla Barrack Asokoro, Abuja
   - Sponsorship info
   - Opening hours

2. **Logo & Support Section**
   - NIMTA logo (links to index.html)
   - Help contact: 321 325 5678
   - "Enroll Now" CTA button

3. **Navigation Menu**
   - Home (with 3 sub-pages)
   - About Us
   - Courses (direct link - dropdown removed)
   - Events (direct link - dropdown removed)
   - Our Teachers (with teacher categories)
   - Blog (direct link - dropdown removed)
   - Shop (with shop pages)
   - Contact (direct link - dropdown removed)

4. **Search & Cart Icons**
   - Search overlay trigger
   - Shopping bag (shows item count)

### Footer Structure (All Pages)
1. **Footer About** - NIMTA description and social links
2. **Quick Links** - Navigation shortcuts
3. **Resources** - FAQ, policies, support links
4. **Contact Info** - Address, phone, email
5. **Copyright** - © 2026 NIMTA Abuja

### Common Features
- **Preloader** - Loading animation (rubix-cube animation)
- **Search Box** - Overlay search form
- **Page Banners** - Hero sections with breadcrumbs
- **Back to Top Button** - Scroll to top functionality

---

## 📞 Contact Information (Site-wide)

- **Address:** Mambilla Barrack, Asokoro, Abuja, Nigeria
- **Phone:** +234 812 345 6789 | 321 325 5678
- **Email:** enroll@nimta.org
- **Hours:** Monday to Friday - 7 AM to 2 PM (varies by page)

---

## 🎨 Branding & Design

### Color Scheme
- **color-1** - Primary theme color (tech track)
- **color-2** - Secondary theme color (vocational track)
- **color-3** - Tertiary theme color (sponsorship)
- **gray-bg** - Light gray backgrounds

### Typography
- Font Awesome icons throughout
- Bootstrap-based responsive typography

---

## 🔌 External Integrations

1. **Google Maps API**
   - Key: AIzaSyDC3Ip9iVC0nIxC6V14CKLQ1HZNF_65qEQ
   - File: map-script.js
   - Used on: contact.html, contact-2.html

2. **Social Media** (Linked but URLs not configured)
   - Facebook
   - Twitter
   - LinkedIn
   - Instagram

---

## 🛠️ Tools & Utilities

### Python Script
- **temp_css_replace.py** - Utility script (purpose: CSS manipulation)

---

## 📋 SEO & Meta Information

### Homepage Meta
- **Title:** NAOWA Institute of Management and Technology Abuja
- **Description:** Nimta — NAOWA Institute of Management and Technology, Abuja. Official site for courses, events, and admissions.
- **Keywords:** Nimta, NAOWA, education, courses, admissions, Abuja
- **OG Image:** images/slider/s-1.jpg

### All Pages Include
- Canonical URLs
- Open Graph tags (Facebook)
- Twitter Card tags
- Responsive viewport settings
- Favicon

---

## 🔄 Recent Changes

### July 15, 2026

#### 1. **REMOVED:** Courses summary section from index.html
- Section ID: `#course-part`
- Removed 5 course cards with teacher information
- Removed "Featured courses" heading
- This cleanup improves page load and focuses homepage on CTAs

#### 2. **REMOVED:** Dropdown navigation submenus (All 14 HTML files)
- **Courses menu:** Removed dropdown with course categories
- **Events menu:** Removed dropdown with event types
- **Blog menu:** Removed dropdown with blog navigation
- **Contact menu:** Removed dropdown with contact page options
- **Result:** Simplified navigation - single-click access to main pages
- **Benefits:** 
  - Cleaner, more professional navigation bar
  - Faster user navigation experience
  - Better mobile responsiveness
  - Reduced navigation complexity

**Files Updated:**
- index.html
- about.html
- blog.html
- blog-singel.html
- blog-singel-1.html
- blog-singel-2.html
- contact.html
- contact-2.html
- courses.html
- events.html
- events-singel.html
- shop.html
- teachers.html
- teachers-singel.html

**Navigation Structure (Updated):**
```
Home (with dropdown) → Home 01, 02, 03
About Us → Direct link
Courses → Direct link (dropdown removed)
Events → Direct link (dropdown removed)
Our Teachers (with dropdown) → All Teachers, Course Instructors
Blog → Direct link (dropdown removed)
Shop (with dropdown) → Shop, Shop Singel
Contact → Direct link (dropdown removed)
```

---

## 📝 Development Notes

### Pages Requiring Content
- courses.html (full course catalog)
- teachers.html (complete teacher directory)
- events.html (event listings)
- shop.html (merchandise/products)

### Forms to Configure
- Contact form AJAX endpoint (ajax-contact.js)
- Newsletter subscription (if applicable)
- Enrollment forms

### Assets to Update
- Replace placeholder teacher names ("Mark anthem")
- Update phone numbers for production
- Configure Google Maps coordinates
- Add real social media URLs
- Update partner logos

---

## 🚀 Deployment Checklist

- [ ] Update Google Maps API key
- [ ] Configure contact form backend
- [ ] Update all placeholder content
- [ ] Test all internal links
- [ ] Optimize images for web
- [ ] Enable SSL certificate
- [ ] Set up analytics tracking
- [ ] Test responsive design on all devices
- [ ] Verify form validation
- [ ] Test cross-browser compatibility

---

## 📌 Key Features

✅ Fully responsive design  
✅ Slick slider integration  
✅ AJAX contact forms  
✅ Animated counters  
✅ Testimonial carousels  
✅ Google Maps integration  
✅ Social media ready  
✅ SEO optimized  
✅ Icon font support  
✅ Shopping cart ready  

---

**End of Code Index**  
*Generated: July 15, 2026*  
*For: NIMTA Abuja Website Project*
