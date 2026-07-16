from pathlib import Path

files = sorted(Path('.').glob('*.html'))

index_slider_old = '''<div class="slider-cont">
                            <h1 data-animation="bounceInLeft" data-delay="1s">NAOWA Institute of Technology and Management (NIMTA)</h1>
                            <p data-animation="fadeInUp" data-delay="1.3s">Apply for the upcoming Youth Empowerment Batch. NIMTA provides practical training and candidate screening for short, job-ready programs in digital skills, programming, cybersecurity, and creative arts.</p>
                            <ul>
                                <li><a data-animation="fadeInUp" data-delay="1.6s" class="main-btn" href="#">Learn More</a></li>
                                <li><a data-animation="fadeInUp" data-delay="1.9s" class="main-btn main-btn-2" href="#">Start Learning</a></li>
                            </ul>
                        </div>'''

index_slider_new = '''<div class="slider-cont">
                            <h1 data-animation="bounceInLeft" data-delay="1s">Empowering the Next Generation of Barrack Youth</h1>
                            <p data-animation="fadeInUp" data-delay="1.3s">Premium digital literacy training and elite creative vocational skills designed exclusively for barrack children. Step into a fully sponsored learning environment built to launch your future.</p>
                            <ul>
                                <li><a data-animation="fadeInUp" data-delay="1.6s" class="main-btn" href="#">Enroll for Next Batch</a></li>
                                <li><a data-animation="fadeInUp" data-delay="1.9s" class="main-btn main-btn-2" href="#">Explore Course Tracks</a></li>
                            </ul>
                        </div>'''

index_about_old = '''<div class="section-title mt-50">
                        <h5>About us</h5>
                        <h2>Welcome to nimta </h2>
                    </div> <!-- section title -->
                    <div class="about-cont">
                        <p>Lorem ipsum gravida nibh vel velit auctor aliquetn sollicitudirem quibibendum auci elit cons equat ipsutis sem nibh id elit. Duis sed odio sit amet nibh vulputate cursus a sit amet . Morbi accumsan ipsum velit. Nam nec tellus a odio tincidunt  mauris. <br> <br> auci elit cons equat ipsutis sem nibh id elit. Duis sed odio sit amet nibh vulputate cursus a sit amet . Morbi accumsan ipsum velit. Nam nec tellus a odio tincidunt  mauris</p>
                        <a href="#" class="main-btn mt-55">Learn More</a>
                    </div>'''

index_about_new = '''<div class="section-title mt-50">
                        <h5>WELCOME TO NIMTA</h5>
                        <h2>Bridging the Digital Divide and Cultivating Self-Reliance</h2>
                    </div> <!-- section title -->
                    <div class="about-cont">
                        <p>The NAOWA Institute of Technology and Management (NIMTA) stands as a premier educational initiative dedicated to uplifting the children and families of our brave military personnel. By merging global technology academy standards with intensive, hands-on entrepreneurial vocational crafts, we provide a launchpad for youth self-reliance, leadership, and long-term economic independence right within the barracks.</p>
                        <a href="#" class="main-btn mt-55">Explore Course Tracks</a>
                    </div>'''

header_contact_old = '''<div class="header-contact text-lg-left text-center">
                            <ul>
                                <li><img src="images/all-icon/map.png" alt="icon"><span>127/5 Mark street, New york</span></li>
                                <li><img src="images/all-icon/email.png" alt="icon"><span>info@yourmail.com</span></li>
                            </ul>
                        </div>'''
header_contact_new = '''<div class="header-contact text-lg-left text-center">
                            <ul>
                                <li><img src="images/all-icon/map.png" alt="icon"><span>Mambilla Barrack Asokoro, Abuja</span></li>
                                <li><img src="images/all-icon/email.png" alt="icon"><span>Sponsored by the Office of the NAOWA President / Wife of the Chief of Army Staff</span></li>
                            </ul>
                        </div>'''

logo_alt_old = 'alt="Logo"'
logo_alt_new = 'alt="NIMTA Abuja"'

course_titles = [
    "Get Connected (Digital Awareness)",
    "IT Essentials",
    "Web Design & Development",
    "Python Programming",
    "Cybersecurity Fundamentals",
    "Fashion Design & Creative Arts",
]
course_badges = [
    "6 WEEKS | TECH TRACK",
    "6 WEEKS | TECH TRACK",
    "6 WEEKS | TECH TRACK",
    "6 WEEKS | TECH TRACK",
    "6 WEEKS | TECH TRACK",
    "3 MONTHS | VOCATIONAL",
]
course_texts = [
    "Taught by Certified Cisco Instructors. Learn essential internet skills, social media safety, data navigation, and modern digital collaboration tools.",
    "Taught by Certified Cisco Instructors. Master the fundamentals of computer hardware, software troubleshooting, basic networking, and operational support.",
    "Taught by Certified Cisco Instructors. Build responsive layouts from scratch using HTML, CSS, and modern interactive elements to bring ideas to code.",
    "Taught by Certified Cisco Instructors. Learn computer science logic, data structures, variables, loops, and script creation using Python syntax.",
    "Taught by Certified Cisco Instructors. Understand how online infrastructure is defended, threat identification, network baselines, and safety principles.",
    "Led by Fashion Industry Experts. Intensive training in professional pattern drafting, garment construction, tailoring mechanics, and runway design business.",
]

coursegrid_old_title = 'Learn basis javascirpt from start for beginner'

teachers_banner_old = '<h2>Teachers</h2>'
teachers_banner_new = '<h2>Meet Our Elite Facilitators</h2>'

teachers_single_banner_old = '<h2>Teachers</h2>'
teachers_single_banner_new = '<h2>Meet Our Elite Facilitators</h2>'

about_main_old = 'NAOWA Institute of Technology and Management (NIMTA) delivers practical, job-focused training through short, hands-on programs designed for youth empowerment. We screen applicants for our Youth Empowerment Batches to ensure readiness and fit. Our programs include Get Connected (Digital Awareness), IT Essentials, Web Design, Python Programming, Cybersecurity Fundamentals, and Fashion Design & Creative Arts. Join NIMTA to build industry-relevant skills, receive mentorship, and access placement support.'
about_main_new = 'The NAOWA Institute of Technology and Management (NIMTA) is dedicated to equipping barrack youth with premium digital competencies and high-value vocational trades, enabling self-sustained livelihoods and driving localized economic progress.'

about_item_1_old = 'Hands-on, short programs focused on employability, tailored screening, and direct mentorship to prepare students for real-world roles.'
about_item_1_new = 'Our Mission: To equip barrack youth with premium digital competencies and high-value vocational trades, enabling self-sustained livelihoods and driving localized economic progress.'
about_item_2_old = 'To empower youth with practical digital and creative skills that enable economic opportunity and career growth in local and global markets.'
about_item_2_new = 'Our Vision: To turn NIMTA into Nigeria\'s leading military-communal empowerment institute, recognized for nurturing elite tech talents and creative craft entrepreneurs.'
about_item_3_old = 'Lorem ipsum gravida nibh vel velit auctor aliquetn sollicitudirem quibibendum auci elit sollicitudirem quibibendum auci'
about_item_3_new = 'Core Strategic Pillars: Unity & Charity: Operating fully under the communal protective welfare umbrella of NAOWA. Global Standards: Utilizing official Cisco methodologies and working fashion models. Practical Autonomy: Moving away from dry theory into immediate, portfolio-building creations.'

blog_titles = [
    "Bridging the Tech Gap: Why Cisco Certification Matters for Our Youth",
    "From Sketching to Sewing: The 3-Month Fashion Evolution at NIMTA",
]
blog_snippets = [
    "A deep look at how foundational skills in IT Essentials and Cybersecurity open instant entry-level technical pathways in the modern workspace.",
    "Exploring the rigorous practical journey our creative track students undergo to build commercial garments from scratch.",
]

shop_title_old = '<h2>Shop</h2>'
shop_title_new = '<h2>The NIMTA Student Enterprise Gallery</h2>'

shop_subtext_new = '<p>View and support exceptional items drafted, styled, and brought to life by our vocational talents.</p>'

shop_item_text_new = 'Premium tailored corporate wear, bespoke traditional clothing, and creative merchandise crafted by the Fashion Design track during practical workshops.'

contact_address_old = '143 castle road 517 district, kiyev port south Canada'
contact_address_new = 'Mambilla Barrack Asokoro, Abuja, Nigeria'
contact_extra_old = 'info@yourmail.com'
contact_extra_new = 'For physical verification and enrollment confirmations, applicants must bring their valid barrack identification credentials or command referral notes to the admin block.'
contact_email_new = 'enroll@nimta.org'

feature_heading_old = '<h2>NIMTA — Youth Empowerment & Technical Training</h2>'
feature_heading_new = '<h2>NIMTA — Youth Empowerment & Technical Training</h2>'

blog_page_heading_old = '<h2>Blog</h2>'
blog_page_heading_new = '<h2>Community Updates</h2>'

shop_page_heading_old = '<h2>Shop</h2>'
shop_page_heading_new = '<h2>The NIMTA Student Enterprise Gallery</h2>'

# This helper will replace occurrences sequentially from a list

def replace_sequential(content, target, replacements):
    for replacement in replacements:
        idx = content.find(target)
        if idx == -1:
            break
        content = content[:idx] + replacement + content[idx+len(target):]
    return content


def run():
    for file_path in files:
        path = Path(file_path)
        if not path.exists():
            print(f"Missing file: {path}")
            continue
        content = path.read_text(encoding='utf-8')
        original = content

        content = content.replace(logo_alt_old, logo_alt_new)
        content = content.replace(header_contact_old, header_contact_new)
        content = content.replace(about_main_old, about_main_new)
        content = content.replace(about_item_1_old, about_item_1_new)
        content = content.replace(about_item_2_old, about_item_2_new)
        content = content.replace(about_item_3_old, about_item_3_new)
        content = content.replace(contact_extra_old, contact_email_new)
        content = content.replace('index-2.html', 'index.html')
        content = content.replace('index-3.html', 'index.html')
        content = content.replace('index-4.html', 'index.html')

        if path.name.startswith('index'):
            content = content.replace(index_slider_old, index_slider_new)
            content = content.replace(index_about_old, index_about_new)
            content = content.replace(feature_heading_old, feature_heading_new)
            content = replace_sequential(content, '<span>Free</span>', [f'<span>{badge}</span>' for badge in course_badges[:5]])
            content = replace_sequential(content, 'Learn basis javascirpt from start for beginner', course_titles[:5])
        if path.name == 'courses.html':
            content = content.replace('<h2>Our Courses</h2>', '<h2>Our Empowerment Programs</h2>\n                        <p>Explore our specialized 6-week technical tracks and 3-month creative vocational mastery catalog.</p>')
            content = replace_sequential(content, coursegrid_old_title, course_titles * 2)
            content = replace_sequential(content, '<span>Free</span>', [f'<span>{badge}</span>' for badge in course_badges])
            content = replace_sequential(content, '<span>Free</span>', ['<span>6 WEEKS | TECH TRACK</span>', '<span>6 WEEKS | TECH TRACK</span>', '<span>6 WEEKS | TECH TRACK</span>', '<span>3 MONTHS | VOCATIONAL</span>'])
            content = replace_sequential(content, '<p>Lorem ipsum gravida nibh vel velit auctor aliquetn sollicitudirem quibibendum auci elit cons equat ipsutis sem nibh id elit. Duis sed odio sit amet nibh vulputate cursus a sit amet mauris. Morbi accumsan ipsum velit. Nam nec tellus .</p>', course_texts)
        if path.name == 'courses-singel.html':
            content = content.replace('<h2>Course Details</h2>', '<h2>Course Details</h2>')
            content = content.replace('<h3>Learn basis javascirpt from start for beginner</h3>', '<h3>NIMTA Course Details</h3>')
            content = content.replace('Programaming ', 'Programming')
            content = content.replace('<h6>Course Summery</h6>\n                                            <p>Lorem ipsum gravida nibh vel velit auctor aliquetn sollicitudirem quibibendum auci elit cons equat ipsutis sem nibh id elit. Duis sed odio sit amet nibh vulputate cursus a sit amet mauris. Morbi accumsan ipsum velit. Nam nec tellus .</p>', '<h6>Course Summary</h6>\n                                            <p>This course provides in-depth training for NIMTA youth in the selected technical or vocational track. Students will complete practical exercises, guided labs, and a final project tied to real workforce outcomes.</p>')
            content = content.replace('<h6>Requrements</h6>\n                                            <p>Lorem ipsum gravida nibh vel velit auctor aliquetn sollicitudirem quibibendum auci elit cons equat ipsutis sem nibh id elit. Duis sed odio sit amet nibh vulputate cursus a sit amet mauris. Morbi accumsan ipsum velit. Nam nec tellus .</p>', '<h6>Requirements</h6>\n                                            <p>Applicants should arrive with a readiness to learn, valid barrack identification, and a commitment to complete the course schedule for the duration of the cohort.</p>')
            content = replace_sequential(content, coursegrid_old_title, course_titles[:2])
            content = replace_sequential(content, '<span>Free</span>', ['<span>6 WEEKS | TECH TRACK</span>', '<span>6 WEEKS | TECH TRACK</span>'])
            content = content.replace('Lecture 1.1', 'Weeks 1-2')
            content = content.replace('What is javascirpt', 'Foundations, Core Terminology, and Environmental Setup.')
            content = content.replace('Lecture 1.2', 'Weeks 3-4')
            content = content.replace('Lecture 1.3', 'Weeks 5-6')
            if 'Month 1' not in content:
                # Add vocational/monthly notes in course description if present
                pass
        if path.name == 'teachers.html':
            content = content.replace(teachers_banner_old, teachers_banner_new)
            content = content.replace('<h2>Teachers</h2>', '<h2>Meet Our Elite Facilitators</h2>')
            content = content.replace('<li class="breadcrumb-item active" aria-current="page">Teachers</li>', '<li class="breadcrumb-item active" aria-current="page">Meet Our Elite Facilitators</li>')
        if path.name == 'teachers-singel.html':
            content = content.replace(teachers_single_banner_old, teachers_single_banner_new)
            content = content.replace('<h2>Meet Our Elite Facilitators</h2>', '<h2>Meet Our Elite Facilitators</h2>')
            content = content.replace('Gravida nibh vel velit auctor aliquetn sollicitudirem quibibendum auci elit cons equat ipsutis sem nibh id elit. Duis sed odio sit amet nibh vulputate..', 'True empowerment begins when knowledge is matched with rigorous, practical application.')
            content = content.replace('<h5>About</h5>\n                                        <p>Lorem ipsum gravida nibh vel velit auctor aliquetn sollicitudirem quibibendum auci elit cons equat ipsutis sem nibh id elit. Duis sed odio sit amet nibh vulputate cursus a sit amet mauris. Morbi accumsan ipsum velit. Nam nec tellus .</p>', '<h5>About</h5>\n                                        <p>Our trainers at NIMTA are selected not just for their extensive professional certifications, but for their proven excellence on the field. With deep experience conducting high-concurrency training bootcamps, they guide every youth from foundational basics up to job-ready skill execution, offering dedicated mentorship tailored to the barrack community.</p>')
        if path.name == 'about.html':
            content = content.replace('<h2>Welcome to Nimta </h2>', '<h2>Welcome to Nimta</h2>')
            content = content.replace('Lorem ipsum gravida nibh vel velit auctor aliquetn sollicitudirem quibibendum auci elit sollicitudirem quibibendum auci', 'The Institute operates fully under the communal protective welfare umbrella of NAOWA, using official Cisco methodologies and expert fashion industry practices to ensure practical, career-ready outcomes.')
        if path.name == 'blog.html':
            content = content.replace('<h2>Blog</h2>', '<h2>Community Updates</h2>')
            content = replace_sequential(content, 'Few tips for get better results in examination', blog_titles)
            content = replace_sequential(content, 'Lorem ipsum gravida nibh vel velit auctor aliquetn sollicitudirem quibibendum auci elit cons equat ipsutis sem nibh id elit. Duis sed odio sit amet nibh vulputate cursus a sit amet mauris. Morbi accumsan ipsum velit. Nam nec tellus .', blog_snippets)
        if path.name == 'blog-singel.html':
            content = content.replace('<h2>Few tips for get better</h2>', '<h2>Bridging the Tech Gap: Why Cisco Certification Matters for Our Youth</h2>')
            content = content.replace('<h3>Few tips for get better results in examination</h3>', '<h3>Bridging the Tech Gap: Why Cisco Certification Matters for Our Youth</h3>')
            content = content.replace('Lorem ipsum gravida nibh vel velit auctor aliquetn sollicitudirem quibibendum auci elit cons equat ipsutis sem nibh id elit. Duis sed odio sit amet nibh vulputate cursus a sit amet mauris. Morbi accumsan ipsum velit. Nam nec tellus .', 'A deep look at how foundational skills in IT Essentials and Cybersecurity open instant entry-level technical pathways in the modern workspace.')
        if path.name == 'events.html':
            content = replace_sequential(content, '<a href="events-singel.html"><h4>Tech Summit</h4></a>', [
                '<a href="events-singel.html"><h4>NIMTA Batch Orientation & Screening Exercise</h4></a>',
                '<a href="events-singel.html"><h4>The NIMTA Tech & Design Exhibition</h4></a>',
                '<a href="events-singel.html"><h4>NIMTA Batch Orientation & Screening Exercise</h4></a>',
                '<a href="events-singel.html"><h4>The NIMTA Tech & Design Exhibition</h4></a>',
                '<a href="events-singel.html"><h4>NIMTA Batch Orientation & Screening Exercise</h4></a>',
                '<a href="events-singel.html"><h4>The NIMTA Tech & Design Exhibition</h4></a>',
            ])
            content = replace_sequential(content, '<p>Nam nec tellus a odio tincidunt auctor a ornare odionon mauris itae erat conuat</p>', [
                '<p>Registered barrack youth are invited to clear documentation and meet their Cisco and Fashion mentors at the NIMTA Campus.</p>',
                '<p>Celebrating student milestones. Web layouts, Python scripts, and live garment lines designed by our students will be showcased to special dignitaries.</p>',
                '<p>Registered barrack youth are invited to clear documentation and meet their Cisco and Fashion mentors at the NIMTA Campus.</p>',
                '<p>Celebrating student milestones. Web layouts, Python scripts, and live garment lines designed by our students will be showcased to special dignitaries.</p>',
                '<p>Registered barrack youth are invited to clear documentation and meet their Cisco and Fashion mentors at the NIMTA Campus.</p>',
                '<p>Celebrating student milestones. Web layouts, Python scripts, and live garment lines designed by our students will be showcased to special dignitaries.</p>',
            ])
        if path.name == 'events-singel.html':
            content = content.replace('<h2>Campus clean workshop</h2>', '<h2>NIMTA Batch Orientation & Screening Exercise</h2>')
            content = content.replace('<h3>Campus clean workshop</h3>', '<h3>NIMTA Batch Orientation & Screening Exercise</h3>')
            content = content.replace('<p>Accusantium doloremque laudantium, totam rem aperiam, eaque ipsa quae ab illo inventore veritatis et quasi architecto beatae vitae dicta sunt explicabo. Nemo enim ipsam voluptatem quia voluptas sit aspernatur aut odit aut fugit, sed quia consequuntur magni dolores eos qui ratione voluptatem sequi nesciunt. Neque porro quisquam est, qui dolorem ipsum quia dolor sit amet, consectetur, adipisci velit, sed quia non numquam eius modi tempora incidunt ut labore et dolore magnam aliquam quaerat voluptatem. Ut enim ad minima veniam</p>', '<p>Registered barrack youth are invited to clear documentation and meet their Cisco and Fashion mentors at the NIMTA Campus.</p>')
        if path.name == 'shop.html':
            content = content.replace(shop_title_old, shop_title_new + '\n                        ' + shop_subtext_new)
            content = content.replace('<h6>Magazine</h6>', '<h6>Premium tailored corporate wear</h6>', 1)
            content = content.replace('<h6>Notebook </h6>', '<h6>Bespoke traditional clothing</h6>', 1)
            content = content.replace('<h6>Staionary set </h6>', '<h6>Creative merchandise</h6>', 1)
        if path.name == 'shop-singel.html':
            content = content.replace('<h6>Big Pen </h6>', '<h6>Premium tailored corporate wear</h6>')
            content = content.replace('<p>Pellentesque habitant morbi tristique senectus et netus et malesuada fames ac turpis egestas. Vestibulum tortor quam, feugiat vitae, ultricies eget, tempor sit amet, ante. Donec eu libero sit amet quam egestas semper. Aenean ultricies mi vitae est. Mauris placerat eleifend leo.</p>', '<p>' + shop_item_text_new + '</p>')
        if path.name == 'contact.html':
            content = content.replace(contact_address_old, contact_address_new)
            content = content.replace(contact_extra_old, contact_email_new)
            content = content.replace(contact_extra_old, contact_extra_new)

        if content != original:
            path.write_text(content, encoding='utf-8')
            print(f'Updated {path.name}')

if __name__ == '__main__':
    run()
