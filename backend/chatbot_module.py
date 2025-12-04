# The 'data' variable now holds the queries and responses from the text file

# Extended dataset with responses
data = [
  (
    "What are the admission requirements for UEM Kolkata?",
    "admission",
    "Admission requirements at UEM Kolkata vary by program. For undergraduate courses like B.Tech, candidates need to have completed 10+2 with specific subject requirements and must qualify for the IEMJEE or other accepted exams. For MBA, a valid score in CAT, MAT, or WBJEMAT is required, followed by GD and a personal interview. Applicants should check eligibility and apply through the UEM Kolkata official website."
),

(
    "Can you tell me about the undergraduate courses offered at UEM Kolkata?",
    "courses",
    "UEM Kolkata provides various undergraduate courses in Engineering (e.g., Computer Science, Electronics), Management (BBA), Law (BBA LLB), and more. These programs are designed to provide comprehensive education in each field, with opportunities for specialization and industry-relevant training."
),

(
    "Who are the faculty members at UEM Kolkata?",
    "faculty",
    "The faculty at UEM Kolkata consists of experienced professionals and academicians. Information about individual faculty members, including their academic backgrounds and areas of research, can be found on the university’s official faculty webpage."
),

(
    "What is the placement record of UEM Kolkata?",
    "placement",
    "UEM Kolkata has a strong placement record, with students securing roles in top companies. In 2022, the highest package offered was INR 72 LPA, with recruiters including Cognizant, Infosys, Byjus, PwC, Wipro, and McAfee. The average CTC stood at INR 8.83 LPA for the year."
),

(
    "Are there scholarships available at UEM Kolkata?",
    "scholarships",
    "Merit-based scholarships are available for both UG and PG students at UEM Kolkata. Scholarships can cover up to 100% of the tuition fee depending on academic performance. A 100% scholarship is offered to students scoring 95% or above in 12th-grade board exams, while other tiers provide 50% and 25% fee coverage."
),

(
    "Can you provide information about UEM Kolkata campus infrastructure?",
    "infrastructure",
    "Spread over 46 acres, the UEM Kolkata campus includes modern classrooms, labs, sports fields, and residential facilities. The library is open 24/7, with a collection of over 9000 books to support academic and research needs."
),

(
    "Tell me about the sports facilities at UEM Kolkata.",
    "sports",
    "UEM Kolkata promotes physical fitness through facilities for sports like football, cricket, and basketball. Students have access to well-maintained fields, gym equipment, and organized tournaments throughout the year."
),

(
    "What is the application process for international students at UEM Kolkata?",
    "admission",
    "International applicants must submit academic transcripts and English proficiency test scores if applicable. Details about international admissions can be found on the UEM Kolkata website."
),

(
    "What is the campus life like at UEM Kolkata?",
    "campus_life",
    "UEM Kolkata encourages students to participate in clubs and societies. Annual events include cultural fests, technical fests, and sports meets that allow students to showcase their talents and engage with the campus community."
),

(
    "Can you provide information about hostel facilities at UEM Kolkata?",
    "hostel",
    "Separate hostel facilities for boys and girls are available at UEM Kolkata. Rooms are well-maintained, and students receive meals three times a day. Hostels are equipped with common areas and recreational facilities to support student life."
),

(
    "What is the seat intake for the B.Tech program at UEM Kolkata?",
    "program_details",
    "The B.Tech program has several branches, with the Computer Science branch having the highest intake of 300 seats. Other branches like Electronics and Communication Engineering and Mechanical Engineering have around 30-120 seats. The course fees for B.Tech range from INR 5.6 - 5.9 lakhs for the entire program."
),

(
    "Who are the top recruiters at UEM Kolkata placements?",
    "placement",
    "Major recruiters at UEM Kolkata include Cognizant, Infosys, PwC, Byjus, and McAfee, which frequently participate in campus placement drives, offering multiple roles across departments."
),

(
    "What is the selection process for various courses at UEM Kolkata?",
    "admission",
    "For B.Tech, BBA, and BCA, selection is based on IEMJEE scores. MBA admissions involve GD and PI rounds for shortlisted candidates, and a final merit list is prepared based on performance."
),

(
    "What is the process for hostel allotment at UEM Kolkata?",
    "hostel",
    "Hostel allotment considers factors like distance from the campus, availability, and student preferences. The hostel office can provide specific guidelines and application details."
),

(
    "What is the annual cultural festival at UEM Kolkata?",
    "events",
    "UEM Kolkata hosts a vibrant cultural festival, Ecstatia, that includes events like dance performances, music competitions, and creative arts exhibitions, providing a platform for students to display their talents."
),
(
    "What criteria do I need to meet for admission to UEM Kolkata?",
    "admission",
    "Admission requirements at UEM Kolkata vary by program. For undergraduate courses like B.Tech, candidates need to have completed 10+2 with specific subject requirements and must qualify for the IEMJEE or other accepted exams. For MBA, a valid score in CAT, MAT, or WBJEMAT is required, followed by GD and a personal interview. Applicants should check eligibility and apply through the UEM Kolkata official website."
),

(
    "Could you tell me more about the undergraduate programs available at UEM Kolkata?",
    "courses",
    "UEM Kolkata provides various undergraduate courses in Engineering (e.g., Computer Science, Electronics), Management (BBA), Law (BBA LLB), and more. These programs are designed to provide comprehensive education in each field, with opportunities for specialization and industry-relevant training."
),

(
    "Who are some of the faculty members at UEM Kolkata?",
    "faculty",
    "The faculty at UEM Kolkata consists of experienced professionals and academicians. Information about individual faculty members, including their academic backgrounds and areas of research, can be found on the university’s official faculty webpage."
),

(
    "What does UEM Kolkata's placement record look like?",
    "placement",
    "UEM Kolkata has a strong placement record, with students securing roles in top companies. In 2022, the highest package offered was INR 72 LPA, with recruiters including Cognizant, Infosys, Byjus, PwC, Wipro, and McAfee. The average CTC stood at INR 8.83 LPA for the year."
),

(
    "Are there any scholarships provided by UEM Kolkata?",
    "scholarships",
    "Merit-based scholarships are available for both UG and PG students at UEM Kolkata. Scholarships can cover up to 100% of the tuition fee depending on academic performance. A 100% scholarship is offered to students scoring 95% or above in 12th-grade board exams, while other tiers provide 50% and 25% fee coverage."
),

(
    "What is the infrastructure like on the UEM Kolkata campus?",
    "infrastructure",
    "Spread over 46 acres, the UEM Kolkata campus includes modern classrooms, labs, sports fields, and residential facilities. The library is open 24/7, with a collection of over 9000 books to support academic and research needs."
),

(
    "What kind of sports facilities does UEM Kolkata offer?",
    "sports",
    "UEM Kolkata promotes physical fitness through facilities for sports like football, cricket, and basketball. Students have access to well-maintained fields, gym equipment, and organized tournaments throughout the year."
),

(
    "How does the international admission process work at UEM Kolkata?",
    "admission",
    "International applicants must submit academic transcripts and English proficiency test scores if applicable. Details about international admissions can be found on the UEM Kolkata website."
),

(
    "What can students expect from campus life at UEM Kolkata?",
    "campus_life",
    "UEM Kolkata encourages students to participate in clubs and societies. Annual events include cultural fests, technical fests, and sports meets that allow students to showcase their talents and engage with the campus community."
),

(
    "What kind of hostel facilities are available for students at UEM Kolkata?",
    "hostel",
    "Separate hostel facilities for boys and girls are available at UEM Kolkata. Rooms are well-maintained, and students receive meals three times a day. Hostels are equipped with common areas and recreational facilities to support student life."
),

(
    "How many seats are available for the B.Tech program at UEM Kolkata?",
    "program_details",
    "The B.Tech program has several branches, with the Computer Science branch having the highest intake of 300 seats. Other branches like Electronics and Communication Engineering and Mechanical Engineering have around 30-120 seats. The course fees for B.Tech range from INR 5.6 - 5.9 lakhs for the entire program."
),

(
    "Which companies recruit from UEM Kolkata during placements?",
    "placement",
    "Major recruiters at UEM Kolkata include Cognizant, Infosys, PwC, Byjus, and McAfee, which frequently participate in campus placement drives, offering multiple roles across departments."
),

(
    "What selection criteria does UEM Kolkata follow for admissions?",
    "admission",
    "For B.Tech, BBA, and BCA, selection is based on IEMJEE scores. MBA admissions involve GD and PI rounds for shortlisted candidates, and a final merit list is prepared based on performance."
),

(
    "How are hostels allotted to students at UEM Kolkata?",
    "hostel",
    "Hostel allotment considers factors like distance from the campus, availability, and student preferences. The hostel office can provide specific guidelines and application details."
),

(
    "What is the name of the main cultural festival at UEM Kolkata?",
    "events",
    "UEM Kolkata hosts a vibrant cultural festival, Ecstatia, that includes events like dance performances, music competitions, and creative arts exhibitions, providing a platform for students to display their talents."
),

(
    "What are the requirements for securing admission at UEM Kolkata?",
    "admission",
    "Admission requirements at UEM Kolkata vary by program. For undergraduate courses like B.Tech, candidates need to have completed 10+2 with specific subject requirements and must qualify for the IEMJEE or other accepted exams. For MBA, a valid score in CAT, MAT, or WBJEMAT is required, followed by GD and a personal interview. Applicants should check eligibility and apply through the UEM Kolkata official website."
),

(
    "Can you describe the undergraduate course options at UEM Kolkata?",
    "courses",
    "UEM Kolkata provides various undergraduate courses in Engineering (e.g., Computer Science, Electronics), Management (BBA), Law (BBA LLB), and more. These programs are designed to provide comprehensive education in each field, with opportunities for specialization and industry-relevant training."
),

(
    "Tell me about the faculty at UEM Kolkata.",
    "faculty",
    "The faculty at UEM Kolkata consists of experienced professionals and academicians. Information about individual faculty members, including their academic backgrounds and areas of research, can be found on the university’s official faculty webpage."
),

(
    "What can you tell me about the placements at UEM Kolkata?",
    "placement",
    "UEM Kolkata has a strong placement record, with students securing roles in top companies. In 2022, the highest package offered was INR 72 LPA, with recruiters including Cognizant, Infosys, Byjus, PwC, Wipro, and McAfee. The average CTC stood at INR 8.83 LPA for the year."
),

(
    "Does UEM Kolkata provide any scholarship opportunities?",
    "scholarships",
    "Merit-based scholarships are available for both UG and PG students at UEM Kolkata. Scholarships can cover up to 100% of the tuition fee depending on academic performance. A 100% scholarship is offered to students scoring 95% or above in 12th-grade board exams, while other tiers provide 50% and 25% fee coverage."
),

(
    "What facilities are available on the UEM Kolkata campus?",
    "infrastructure",
    "Spread over 46 acres, the UEM Kolkata campus includes modern classrooms, labs, sports fields, and residential facilities. The library is open 24/7, with a collection of over 9000 books to support academic and research needs."
),

(
    "What sports can students play at UEM Kolkata?",
    "sports",
    "UEM Kolkata promotes physical fitness through facilities for sports like football, cricket, and basketball. Students have access to well-maintained fields, gym equipment, and organized tournaments throughout the year."
),

(
    "What is the admission process for international students at UEM Kolkata?",
    "admission",
    "International applicants must submit academic transcripts and English proficiency test scores if applicable. Details about international admissions can be found on the UEM Kolkata website."
),

(
    "What activities are part of campus life at UEM Kolkata?",
    "campus_life",
    "UEM Kolkata encourages students to participate in clubs and societies. Annual events include cultural fests, technical fests, and sports meets that allow students to showcase their talents and engage with the campus community."
),

(
    "How does the hostel system work at UEM Kolkata?",
    "hostel",
    "Separate hostel facilities for boys and girls are available at UEM Kolkata. Rooms are well-maintained, and students receive meals three times a day. Hostels are equipped with common areas and recreational facilities to support student life."
),

(
    "How many seats are offered in the B.Tech program at UEM Kolkata?",
    "program_details",
    "The B.Tech program has several branches, with the Computer Science branch having the highest intake of 300 seats. Other branches like Electronics and Communication Engineering and Mechanical Engineering have around 30-120 seats. The course fees for B.Tech range from INR 5.6 - 5.9 lakhs for the entire program."
),

(
    "Who are some of the key recruiters in UEM Kolkata's placement drives?",
    "placement",
    "Major recruiters at UEM Kolkata include Cognizant, Infosys, PwC, Byjus, and McAfee, which frequently participate in campus placement drives, offering multiple roles across departments."
),

(
    "What is the selection procedure for admissions at UEM Kolkata?",
    "admission",
    "For B.Tech, BBA, and BCA, selection is based on IEMJEE scores. MBA admissions involve GD and PI rounds for shortlisted candidates, and a final merit list is prepared based on performance."
),

(
    "How are hostels assigned to students at UEM Kolkata?",
    "hostel",
    "Hostel allotment considers factors like distance from the campus, availability, and student preferences. The hostel office can provide specific guidelines and application details."
),

(
    "What is the main cultural event at UEM Kolkata called?",
    "events",
    "UEM Kolkata hosts a vibrant cultural festival, Ecstatia, that includes events like dance performances, music competitions, and creative arts exhibitions, providing a platform for students to display their talents."
),
(
    "What are the educational qualifications required for admission to UEM Kolkata?",
    "admission",
    "Admission requirements at UEM Kolkata vary by program. For undergraduate courses like B.Tech, candidates need to have completed 10+2 with specific subject requirements and must qualify for the IEMJEE or other accepted exams. For MBA, a valid score in CAT, MAT, or WBJEMAT is required, followed by GD and a personal interview. Applicants should check eligibility and apply through the UEM Kolkata official website."
),

(
    "What undergraduate degrees are available at UEM Kolkata?",
    "courses",
    "UEM Kolkata provides various undergraduate courses in Engineering (e.g., Computer Science, Electronics), Management (BBA), Law (BBA LLB), and more. These programs are designed to provide comprehensive education in each field, with opportunities for specialization and industry-relevant training."
),

(
    "What can you tell me about the faculty at UEM Kolkata?",
    "faculty",
    "The faculty at UEM Kolkata consists of experienced professionals and academicians. Information about individual faculty members, including their academic backgrounds and areas of research, can be found on the university’s official faculty webpage."
),

(
    "How is UEM Kolkata’s placement performance?",
    "placement",
    "UEM Kolkata has a strong placement record, with students securing roles in top companies. In 2022, the highest package offered was INR 72 LPA, with recruiters including Cognizant, Infosys, Byjus, PwC, Wipro, and McAfee. The average CTC stood at INR 8.83 LPA for the year."
),

(
    "What kind of scholarships does UEM Kolkata offer?",
    "scholarships",
    "Merit-based scholarships are available for both UG and PG students at UEM Kolkata. Scholarships can cover up to 100% of the tuition fee depending on academic performance. A 100% scholarship is offered to students scoring 95% or above in 12th-grade board exams, while other tiers provide 50% and 25% fee coverage."
),

(
    "How does UEM Kolkata’s infrastructure support student learning?",
    "infrastructure",
    "Spread over 46 acres, the UEM Kolkata campus includes modern classrooms, labs, sports fields, and residential facilities. The library is open 24/7, with a collection of over 9000 books to support academic and research needs."
),

(
    "What athletic facilities are available to UEM Kolkata students?",
    "sports",
    "UEM Kolkata promotes physical fitness through facilities for sports like football, cricket, and basketball. Students have access to well-maintained fields, gym equipment, and organized tournaments throughout the year."
),

(
    "What should international students know about applying to UEM Kolkata?",
    "admission",
    "International applicants must submit academic transcripts and English proficiency test scores if applicable. Details about international admissions can be found on the UEM Kolkata website."
),

(
    "How would you describe student life at UEM Kolkata?",
    "campus_life",
    "UEM Kolkata encourages students to participate in clubs and societies. Annual events include cultural fests, technical fests, and sports meets that allow students to showcase their talents and engage with the campus community."
),

(
    "Are hostel facilities provided at UEM Kolkata?",
    "hostel",
    "Separate hostel facilities for boys and girls are available at UEM Kolkata. Rooms are well-maintained, and students receive meals three times a day. Hostels are equipped with common areas and recreational facilities to support student life."
),

(
    "How many seats are allocated to different B.Tech branches at UEM Kolkata?",
    "program_details",
    "The B.Tech program has several branches, with the Computer Science branch having the highest intake of 300 seats. Other branches like Electronics and Communication Engineering and Mechanical Engineering have around 30-120 seats. The course fees for B.Tech range from INR 5.6 - 5.9 lakhs for the entire program."
),

(
    "Which companies participate in UEM Kolkata's recruitment drives?",
    "placement",
    "Major recruiters at UEM Kolkata include Cognizant, Infosys, PwC, Byjus, and McAfee, which frequently participate in campus placement drives, offering multiple roles across departments."
),

(
    "How are admissions selected at UEM Kolkata?",
    "admission",
    "For B.Tech, BBA, and BCA, selection is based on IEMJEE scores. MBA admissions involve GD and PI rounds for shortlisted candidates, and a final merit list is prepared based on performance."
),

(
    "What is the process for securing a hostel room at UEM Kolkata?",
    "hostel",
    "Hostel allotment considers factors like distance from the campus, availability, and student preferences. The hostel office can provide specific guidelines and application details."
),

(
    "Does UEM Kolkata host any cultural events?",
    "events",
    "UEM Kolkata hosts a vibrant cultural festival, Ecstatia, that includes events like dance performances, music competitions, and creative arts exhibitions, providing a platform for students to display their talents."
),

(
    "What are the key requirements for UEM Kolkata admissions?",
    "admission",
    "Admission requirements at UEM Kolkata vary by program. For undergraduate courses like B.Tech, candidates need to have completed 10+2 with specific subject requirements and must qualify for the IEMJEE or other accepted exams. For MBA, a valid score in CAT, MAT, or WBJEMAT is required, followed by GD and a personal interview. Applicants should check eligibility and apply through the UEM Kolkata official website."
),

(
    "What kinds of undergraduate programs does UEM Kolkata offer?",
    "courses",
    "UEM Kolkata provides various undergraduate courses in Engineering (e.g., Computer Science, Electronics), Management (BBA), Law (BBA LLB), and more. These programs are designed to provide comprehensive education in each field, with opportunities for specialization and industry-relevant training."
),

(
    "Can you share details about the faculty team at UEM Kolkata?",
    "faculty",
    "The faculty at UEM Kolkata consists of experienced professionals and academicians. Information about individual faculty members, including their academic backgrounds and areas of research, can be found on the university’s official faculty webpage."
),

(
    "What kind of placements can students expect at UEM Kolkata?",
    "placement",
    "UEM Kolkata has a strong placement record, with students securing roles in top companies. In 2022, the highest package offered was INR 72 LPA, with recruiters including Cognizant, Infosys, Byjus, PwC, Wipro, and McAfee. The average CTC stood at INR 8.83 LPA for the year."
),

(
    "Are scholarships available for students at UEM Kolkata?",
    "scholarships",
    "Merit-based scholarships are available for both UG and PG students at UEM Kolkata. Scholarships can cover up to 100% of the tuition fee depending on academic performance. A 100% scholarship is offered to students scoring 95% or above in 12th-grade board exams, while other tiers provide 50% and 25% fee coverage."
),

(
    "What infrastructure does UEM Kolkata provide for students?",
    "infrastructure",
    "Spread over 46 acres, the UEM Kolkata campus includes modern classrooms, labs, sports fields, and residential facilities. The library is open 24/7, with a collection of over 9000 books to support academic and research needs."
),

(
    "What sports facilities are offered to students at UEM Kolkata?",
    "sports",
    "UEM Kolkata promotes physical fitness through facilities for sports like football, cricket, and basketball. Students have access to well-maintained fields, gym equipment, and organized tournaments throughout the year."
),

(
    "How does the admission process work for international students at UEM Kolkata?",
    "admission",
    "International applicants must submit academic transcripts and English proficiency test scores if applicable. Details about international admissions can be found on the UEM Kolkata website."
),

(
    "What is life like on the UEM Kolkata campus?",
    "campus_life",
    "UEM Kolkata encourages students to participate in clubs and societies. Annual events include cultural fests, technical fests, and sports meets that allow students to showcase their talents and engage with the campus community."
),

(
    "Is there hostel accommodation at UEM Kolkata?",
    "hostel",
    "Separate hostel facilities for boys and girls are available at UEM Kolkata. Rooms are well-maintained, and students receive meals three times a day. Hostels are equipped with common areas and recreational facilities to support student life."
),

(
    "How many seats are available in each branch of B.Tech at UEM Kolkata?",
    "program_details",
    "The B.Tech program has several branches, with the Computer Science branch having the highest intake of 300 seats. Other branches like Electronics and Communication Engineering and Mechanical Engineering have around 30-120 seats. The course fees for B.Tech range from INR 5.6 - 5.9 lakhs for the entire program."
),

(
    "Who are the key recruiters during UEM Kolkata's placement season?",
    "placement",
    "Major recruiters at UEM Kolkata include Cognizant, Infosys, PwC, Byjus, and McAfee, which frequently participate in campus placement drives, offering multiple roles across departments."
),

(
    "How does the selection process at UEM Kolkata work?",
    "admission",
    "For B.Tech, BBA, and BCA, selection is based on IEMJEE scores. MBA admissions involve GD and PI rounds for shortlisted candidates, and a final merit list is prepared based on performance."
),

(
    "What is the process to apply for hostel accommodation at UEM Kolkata?",
    "hostel",
    "Hostel allotment considers factors like distance from the campus, availability, and student preferences. The hostel office can provide specific guidelines and application details."
),

(
    "Does UEM Kolkata have an annual cultural fest?",
    "events",
    "UEM Kolkata hosts a vibrant cultural festival, Ecstatia, that includes events like dance performances, music competitions, and creative arts exhibitions, providing a platform for students to display their talents."
),
(
    "What are the specific qualifications needed for different programs at UEM Kolkata?",
    "admission",
    "Admission requirements at UEM Kolkata vary by program. For undergraduate courses like B.Tech, candidates need to have completed 10+2 with specific subject requirements and must qualify for the IEMJEE or other accepted exams. For MBA, a valid score in CAT, MAT, or WBJEMAT is required, followed by GD and a personal interview. Applicants should check eligibility and apply through the UEM Kolkata official website."
),

(
    "Can you provide an overview of the undergraduate courses at UEM Kolkata?",
    "courses",
    "UEM Kolkata provides various undergraduate courses in Engineering (e.g., Computer Science, Electronics), Management (BBA), Law (BBA LLB), and more. These programs are designed to provide comprehensive education in each field, with opportunities for specialization and industry-relevant training."
),

(
    "What is the profile of faculty members at UEM Kolkata?",
    "faculty",
    "The faculty at UEM Kolkata consists of experienced professionals and academicians. Information about individual faculty members, including their academic backgrounds and areas of research, can be found on the university’s official faculty webpage."
),

(
    "How does UEM Kolkata perform in terms of student placements?",
    "placement",
    "UEM Kolkata has a strong placement record, with students securing roles in top companies. In 2022, the highest package offered was INR 72 LPA, with recruiters including Cognizant, Infosys, Byjus, PwC, Wipro, and McAfee. The average CTC stood at INR 8.83 LPA for the year."
),

(
    "Are there merit scholarships available at UEM Kolkata?",
    "scholarships",
    "Merit-based scholarships are available for both UG and PG students at UEM Kolkata. Scholarships can cover up to 100% of the tuition fee depending on academic performance. A 100% scholarship is offered to students scoring 95% or above in 12th-grade board exams, while other tiers provide 50% and 25% fee coverage."
),

(
    "What kind of facilities does the UEM Kolkata campus offer?",
    "infrastructure",
    "Spread over 46 acres, the UEM Kolkata campus includes modern classrooms, labs, sports fields, and residential facilities. The library is open 24/7, with a collection of over 9000 books to support academic and research needs."
),

(
    "What athletic opportunities are available for students at UEM Kolkata?",
    "sports",
    "UEM Kolkata promotes physical fitness through facilities for sports like football, cricket, and basketball. Students have access to well-maintained fields, gym equipment, and organized tournaments throughout the year."
),

(
    "How should international students apply to UEM Kolkata?",
    "admission",
    "International applicants must submit academic transcripts and English proficiency test scores if applicable. Details about international admissions can be found on the UEM Kolkata website."
),

(
    "What is life like for students living on UEM Kolkata's campus?",
    "campus_life",
    "UEM Kolkata encourages students to participate in clubs and societies. Annual events include cultural fests, technical fests, and sports meets that allow students to showcase their talents and engage with the campus community."
),

(
    "Does UEM Kolkata provide hostel facilities for students?",
    "hostel",
    "Separate hostel facilities for boys and girls are available at UEM Kolkata. Rooms are well-maintained, and students receive meals three times a day. Hostels are equipped with common areas and recreational facilities to support student life."
),

(
    "How are seats allocated in the B.Tech program at UEM Kolkata?",
    "program_details",
    "The B.Tech program has several branches, with the Computer Science branch having the highest intake of 300 seats. Other branches like Electronics and Communication Engineering and Mechanical Engineering have around 30-120 seats. The course fees for B.Tech range from INR 5.6 - 5.9 lakhs for the entire program."
),

(
    "Who are some prominent companies that hire from UEM Kolkata?",
    "placement",
    "Major recruiters at UEM Kolkata include Cognizant, Infosys, PwC, Byjus, and McAfee, which frequently participate in campus placement drives, offering multiple roles across departments."
),

(
    "How does UEM Kolkata select students for its various programs?",
    "admission",
    "For B.Tech, BBA, and BCA, selection is based on IEMJEE scores. MBA admissions involve GD and PI rounds for shortlisted candidates, and a final merit list is prepared based on performance."
),

(
    "What is the procedure for hostel allocation at UEM Kolkata?",
    "hostel",
    "Hostel allotment considers factors like distance from the campus, availability, and student preferences. The hostel office can provide specific guidelines and application details."
),

(
    "What major cultural events does UEM Kolkata organize for students?",
    "events",
    "UEM Kolkata hosts a vibrant cultural festival, Ecstatia, that includes events like dance performances, music competitions, and creative arts exhibitions, providing a platform for students to display their talents."
),

(
    "What qualifications do I need for UEM Kolkata admissions?",
    "admission",
    "Admission requirements at UEM Kolkata vary by program. For undergraduate courses like B.Tech, candidates need to have completed 10+2 with specific subject requirements and must qualify for the IEMJEE or other accepted exams. For MBA, a valid score in CAT, MAT, or WBJEMAT is required, followed by GD and a personal interview. Applicants should check eligibility and apply through the UEM Kolkata official website."
),

(
    "Which undergraduate programs are available for study at UEM Kolkata?",
    "courses",
    "UEM Kolkata provides various undergraduate courses in Engineering (e.g., Computer Science, Electronics), Management (BBA), Law (BBA LLB), and more. These programs are designed to provide comprehensive education in each field, with opportunities for specialization and industry-relevant training."
),

(
    "Could you describe UEM Kolkata's faculty members?",
    "faculty",
    "The faculty at UEM Kolkata consists of experienced professionals and academicians. Information about individual faculty members, including their academic backgrounds and areas of research, can be found on the university’s official faculty webpage."
),

(
    "What type of placements can students expect from UEM Kolkata?",
    "placement",
    "UEM Kolkata has a strong placement record, with students securing roles in top companies. In 2022, the highest package offered was INR 72 LPA, with recruiters including Cognizant, Infosys, Byjus, PwC, Wipro, and McAfee. The average CTC stood at INR 8.83 LPA for the year."
),

(
    "Does UEM Kolkata offer financial assistance or scholarships?",
    "scholarships",
    "Merit-based scholarships are available for both UG and PG students at UEM Kolkata. Scholarships can cover up to 100% of the tuition fee depending on academic performance. A 100% scholarship is offered to students scoring 95% or above in 12th-grade board exams, while other tiers provide 50% and 25% fee coverage."
),

(
    "What academic and recreational facilities does UEM Kolkata offer?",
    "infrastructure",
    "Spread over 46 acres, the UEM Kolkata campus includes modern classrooms, labs, sports fields, and residential facilities. The library is open 24/7, with a collection of over 9000 books to support academic and research needs."
),

(
    "Are sports and fitness activities available to UEM Kolkata students?",
    "sports",
    "UEM Kolkata promotes physical fitness through facilities for sports like football, cricket, and basketball. Students have access to well-maintained fields, gym equipment, and organized tournaments throughout the year."
),

(
    "What is the process for foreign students applying to UEM Kolkata?",
    "admission",
    "International applicants must submit academic transcripts and English proficiency test scores if applicable. Details about international admissions can be found on the UEM Kolkata website."
),

(
    "What does student life entail at UEM Kolkata?",
    "campus_life",
    "UEM Kolkata encourages students to participate in clubs and societies. Annual events include cultural fests, technical fests, and sports meets that allow students to showcase their talents and engage with the campus community."
),

(
    "Is there hostel accommodation for UEM Kolkata students?",
    "hostel",
    "Separate hostel facilities for boys and girls are available at UEM Kolkata. Rooms are well-maintained, and students receive meals three times a day. Hostels are equipped with common areas and recreational facilities to support student life."
),

(
    "How many seats are available for B.Tech branches at UEM Kolkata?",
    "program_details",
    "The B.Tech program has several branches, with the Computer Science branch having the highest intake of 300 seats. Other branches like Electronics and Communication Engineering and Mechanical Engineering have around 30-120 seats. The course fees for B.Tech range from INR 5.6 - 5.9 lakhs for the entire program."
),

(
    "Who are some of the well-known recruiters at UEM Kolkata?",
    "placement",
    "Major recruiters at UEM Kolkata include Cognizant, Infosys, PwC, Byjus, and McAfee, which frequently participate in campus placement drives, offering multiple roles across departments."
),

(
    "What criteria are used for selecting students at UEM Kolkata?",
    "admission",
    "For B.Tech, BBA, and BCA, selection is based on IEMJEE scores. MBA admissions involve GD and PI rounds for shortlisted candidates, and a final merit list is prepared based on performance."
),

(
    "How are hostel rooms allocated to students at UEM Kolkata?",
    "hostel",
    "Hostel allotment considers factors like distance from the campus, availability, and student preferences. The hostel office can provide specific guidelines and application details."
),

(
    "What is the main cultural fest at UEM Kolkata?",
    "events",
    "UEM Kolkata hosts a vibrant cultural festival, Ecstatia, that includes events like dance performances, music competitions, and creative arts exhibitions, providing a platform for students to display their talents."
),

(
    "What prerequisites are required for admission to UEM Kolkata?",
    "admission",
    "Admission requirements at UEM Kolkata vary by program. For undergraduate courses like B.Tech, candidates need to have completed 10+2 with specific subject requirements and must qualify for the IEMJEE or other accepted exams. For MBA, a valid score in CAT, MAT, or WBJEMAT is required, followed by GD and a personal interview. Applicants should check eligibility and apply through the UEM Kolkata official website."
),

(
    "What kinds of degrees can I pursue at UEM Kolkata?",
    "courses",
    "UEM Kolkata provides various undergraduate courses in Engineering (e.g., Computer Science, Electronics), Management (BBA), Law (BBA LLB), and more. These programs are designed to provide comprehensive education in each field, with opportunities for specialization and industry-relevant training."
),

(
    "How experienced are the faculty at UEM Kolkata?",
    "faculty",
    "The faculty at UEM Kolkata consists of experienced professionals and academicians. Information about individual faculty members, including their academic backgrounds and areas of research, can be found on the university’s official faculty webpage."
),

(
    "What kind of placement packages do students receive at UEM Kolkata?",
    "placement",
    "UEM Kolkata has a strong placement record, with students securing roles in top companies. In 2022, the highest package offered was INR 72 LPA, with recruiters including Cognizant, Infosys, Byjus, PwC, Wipro, and McAfee. The average CTC stood at INR 8.83 LPA for the year."
),
(
    "What is the eligibility criteria for UEM Kolkata programs?",
    "admission",
    "Admission requirements at UEM Kolkata vary by program. For undergraduate courses like B.Tech, candidates need to have completed 10+2 with specific subject requirements and must qualify for the IEMJEE or other accepted exams. For MBA, a valid score in CAT, MAT, or WBJEMAT is required, followed by GD and a personal interview. Applicants should check eligibility and apply through the UEM Kolkata official website."
),

(
    "What undergraduate degrees are offered at UEM Kolkata?",
    "courses",
    "UEM Kolkata provides various undergraduate courses in Engineering (e.g., Computer Science, Electronics), Management (BBA), Law (BBA LLB), and more. These programs are designed to provide comprehensive education in each field, with opportunities for specialization and industry-relevant training."
),

(
    "Could you provide details on the faculty team at UEM Kolkata?",
    "faculty",
    "The faculty at UEM Kolkata consists of experienced professionals and academicians. Information about individual faculty members, including their academic backgrounds and areas of research, can be found on the university’s official faculty webpage."
),

(
    "What placement opportunities are available to UEM Kolkata students?",
    "placement",
    "UEM Kolkata has a strong placement record, with students securing roles in top companies. In 2022, the highest package offered was INR 72 LPA, with recruiters including Cognizant, Infosys, Byjus, PwC, Wipro, and McAfee. The average CTC stood at INR 8.83 LPA for the year."
),

(
    "Does UEM Kolkata offer any scholarships to its students?",
    "scholarships",
    "Merit-based scholarships are available for both UG and PG students at UEM Kolkata. Scholarships can cover up to 100% of the tuition fee depending on academic performance. A 100% scholarship is offered to students scoring 95% or above in 12th-grade board exams, while other tiers provide 50% and 25% fee coverage."
),

(
    "How is the UEM Kolkata campus equipped to support students?",
    "infrastructure",
    "Spread over 46 acres, the UEM Kolkata campus includes modern classrooms, labs, sports fields, and residential facilities. The library is open 24/7, with a collection of over 9000 books to support academic and research needs."
),

(
    "What kind of sports facilities are provided at UEM Kolkata?",
    "sports",
    "UEM Kolkata promotes physical fitness through facilities for sports like football, cricket, and basketball. Students have access to well-maintained fields, gym equipment, and organized tournaments throughout the year."
),

(
    "What are the steps for international students to apply to UEM Kolkata?",
    "admission",
    "International applicants must submit academic transcripts and English proficiency test scores if applicable. Details about international admissions can be found on the UEM Kolkata website."
),

(
    "What’s the student life like on campus at UEM Kolkata?",
    "campus_life",
    "UEM Kolkata encourages students to participate in clubs and societies. Annual events include cultural fests, technical fests, and sports meets that allow students to showcase their talents and engage with the campus community."
),

(
    "What hostel amenities are available for students at UEM Kolkata?",
    "hostel",
    "Separate hostel facilities for boys and girls are available at UEM Kolkata. Rooms are well-maintained, and students receive meals three times a day. Hostels are equipped with common areas and recreational facilities to support student life."
),

(
    "How many seats are there in the B.Tech Computer Science program at UEM Kolkata?",
    "program_details",
    "The B.Tech program has several branches, with the Computer Science branch having the highest intake of 300 seats. Other branches like Electronics and Communication Engineering and Mechanical Engineering have around 30-120 seats. The course fees for B.Tech range from INR 5.6 - 5.9 lakhs for the entire program."
),

(
    "Which companies regularly recruit from UEM Kolkata?",
    "placement",
    "Major recruiters at UEM Kolkata include Cognizant, Infosys, PwC, Byjus, and McAfee, which frequently participate in campus placement drives, offering multiple roles across departments."
),

(
    "How are admissions decided at UEM Kolkata?",
    "admission",
    "For B.Tech, BBA, and BCA, selection is based on IEMJEE scores. MBA admissions involve GD and PI rounds for shortlisted candidates, and a final merit list is prepared based on performance."
),

(
    "How are hostel rooms assigned at UEM Kolkata?",
    "hostel",
    "Hostel allotment considers factors like distance from the campus, availability, and student preferences. The hostel office can provide specific guidelines and application details."
),

(
    "What events are part of UEM Kolkata’s cultural life?",
    "events",
    "UEM Kolkata hosts a vibrant cultural festival, Ecstatia, that includes events like dance performances, music competitions, and creative arts exhibitions, providing a platform for students to display their talents."
),

(
    "What basic requirements must be met to apply to UEM Kolkata?",
    "admission",
    "Admission requirements at UEM Kolkata vary by program. For undergraduate courses like B.Tech, candidates need to have completed 10+2 with specific subject requirements and must qualify for the IEMJEE or other accepted exams. For MBA, a valid score in CAT, MAT, or WBJEMAT is required, followed by GD and a personal interview. Applicants should check eligibility and apply through the UEM Kolkata official website."
),

(
    "Which undergraduate programs can I choose from at UEM Kolkata?",
    "courses",
    "UEM Kolkata provides various undergraduate courses in Engineering (e.g., Computer Science, Electronics), Management (BBA), Law (BBA LLB), and more. These programs are designed to provide comprehensive education in each field, with opportunities for specialization and industry-relevant training."
),

(
    "How qualified is the teaching staff at UEM Kolkata?",
    "faculty",
    "The faculty at UEM Kolkata consists of experienced professionals and academicians. Information about individual faculty members, including their academic backgrounds and areas of research, can be found on the university’s official faculty webpage."
),

(
    "What career opportunities are available for UEM Kolkata graduates?",
    "placement",
    "UEM Kolkata has a strong placement record, with students securing roles in top companies. In 2022, the highest package offered was INR 72 LPA, with recruiters including Cognizant, Infosys, Byjus, PwC, Wipro, and McAfee. The average CTC stood at INR 8.83 LPA for the year."
),

(
    "Does UEM Kolkata provide scholarships based on academic merit?",
    "scholarships",
    "Merit-based scholarships are available for both UG and PG students at UEM Kolkata. Scholarships can cover up to 100% of the tuition fee depending on academic performance. A 100% scholarship is offered to students scoring 95% or above in 12th-grade board exams, while other tiers provide 50% and 25% fee coverage."
),

(
    "What types of facilities does the UEM Kolkata campus offer?",
    "infrastructure",
    "Spread over 46 acres, the UEM Kolkata campus includes modern classrooms, labs, sports fields, and residential facilities. The library is open 24/7, with a collection of over 9000 books to support academic and research needs."
),

(
    "Does UEM Kolkata provide sports facilities for students?",
    "sports",
    "UEM Kolkata promotes physical fitness through facilities for sports like football, cricket, and basketball. Students have access to well-maintained fields, gym equipment, and organized tournaments throughout the year."
),

(
    "What application steps do international students need to follow for UEM Kolkata?",
    "admission",
    "International applicants must submit academic transcripts and English proficiency test scores if applicable. Details about international admissions can be found on the UEM Kolkata website."
),

(
    "What are some features of student life at UEM Kolkata?",
    "campus_life",
    "UEM Kolkata encourages students to participate in clubs and societies. Annual events include cultural fests, technical fests, and sports meets that allow students to showcase their talents and engage with the campus community."
),

(
    "Are there separate hostels for male and female students at UEM Kolkata?",
    "hostel",
    "Separate hostel facilities for boys and girls are available at UEM Kolkata. Rooms are well-maintained, and students receive meals three times a day. Hostels are equipped with common areas and recreational facilities to support student life."
),

(
    "What is the intake capacity for various B.Tech specializations at UEM Kolkata?",
    "program_details",
    "The B.Tech program has several branches, with the Computer Science branch having the highest intake of 300 seats. Other branches like Electronics and Communication Engineering and Mechanical Engineering have around 30-120 seats. The course fees for B.Tech range from INR 5.6 - 5.9 lakhs for the entire program."
),

(
    "Who are some top employers that hire from UEM Kolkata?",
    "placement",
    "Major recruiters at UEM Kolkata include Cognizant, Infosys, PwC, Byjus, and McAfee, which frequently participate in campus placement drives, offering multiple roles across departments."
),

(
    "What admission process is followed at UEM Kolkata?",
    "admission",
    "Admission requirements at UEM Kolkata vary by program. For undergraduate courses like B.Tech, candidates need to have completed 10+2 with specific subject requirements and must qualify for the IEMJEE or other accepted exams. For MBA, a valid score in CAT, MAT, or WBJEMAT is required, followed by GD and a personal interview. Applicants should check eligibility and apply through the UEM Kolkata official website."
),
]



import nltk
from nltk.corpus import stopwords
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.model_selection import train_test_split, GridSearchCV, StratifiedKFold
from sklearn.pipeline import Pipeline
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import precision_score, recall_score, f1_score, accuracy_score
import string
from collections import defaultdict
import random

# Download required NLTK resources
nltk.download("punkt")
nltk.download("stopwords")

# Set global random seed for consistency
random.seed(42)

# Convert the dataset into a dictionary grouped by category
category_dict = defaultdict(list)
for query, category, response in data:
    category_dict[category].append((query, category, response))

# Balance the dataset by oversampling categories with fewer instances
max_instances = max(len(instances) for instances in category_dict.values())
balanced_data = []
for category, instances in category_dict.items():
    instances = instances * (max_instances // len(instances))
    instances += random.sample(instances, max_instances % len(instances))
    balanced_data.extend(instances)

# Define stopwords and punctuation
stop_words = set(stopwords.words("english"))
punctuations = string.punctuation

# Preprocessing function using lemmatization
def preprocess_text(text):
    lemmatizer = nltk.WordNetLemmatizer()
    words = nltk.word_tokenize(text.lower())
    words = [
        lemmatizer.lemmatize(word)
        for word in words
        if word.isalnum() and word not in stop_words
    ]
    return " ".join(words)

# Load and preprocess data
X, y, responses = zip(*balanced_data)
X = [preprocess_text(query) for query in X]

# Split the dataset into training and testing sets with stratified sampling
X_train, X_test, y_train, y_test, responses_train, responses_test = train_test_split(
    X, y, responses, test_size=0.2, stratify=y, random_state=42
)

# Define the RandomForest model with controlled parameters for reproducibility
pipeline = Pipeline([
    ("tfidf", TfidfVectorizer()),
    ("classifier", RandomForestClassifier(n_estimators=100, max_depth=None, random_state=42))
])

# Set up cross-validation with fixed splits for consistent results
cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)

# Perform GridSearchCV with only the fixed RandomForest model
grid = GridSearchCV(pipeline, param_grid={}, cv=cv, scoring="f1_weighted")
grid.fit(X_train, y_train)

# Evaluate on the test set
predictions = grid.best_estimator_.predict(X_test)
accuracy = accuracy_score(y_test, predictions)
precision = precision_score(y_test, predictions, average="weighted")
recall = recall_score(y_test, predictions, average="weighted")
f1 = f1_score(y_test, predictions, average="weighted")

print("\nFinal Evaluation Metrics:")
print(f"Accuracy: {accuracy:.4f}")
print(f"Precision: {precision:.4f}")
print(f"Recall: {recall:.4f}")
print(f"F1 Score: {f1:.4f}")

# Save the best model for the chatbot function
best_model = grid.best_estimator_

# Chatbot function
def chatbot(query):
    preprocessed_query = preprocess_text(query)
    category = best_model.predict([preprocessed_query])[0]
    
    try:
        response_index = y_train.index(category)
        response = responses_train[response_index]
    except ValueError:
        response = "I'm sorry, I couldn't find an answer to your question."

    return response

# Test the chatbot with a sample query
sample_query = "What are the admission requirements for UEM Kolkata?"
chatbot_response = chatbot(sample_query)
print("\nChatbot Response:")
print(chatbot_response)

