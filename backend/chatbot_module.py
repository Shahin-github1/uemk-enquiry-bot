# The 'data' variable now holds the queries and responses from the text file

# Expanded and robust dataset with unique intent categories mapping to specific responses
data = [
    # admission_general
    ("What are the admission requirements for UEM Kolkata?", "admission_general", "Admission requirements at UEM Kolkata vary by program. For undergraduate courses like B.Tech, candidates need to have completed 10+2 with specific subject requirements and must qualify for the IEMJEE or other accepted exams. For MBA, a valid score in CAT, MAT, or WBJEMAT is required, followed by GD and a personal interview. Applicants should check eligibility and apply through the UEM Kolkata official website."),
    ("how to get admission in uemk", "admission_general", "Admission requirements at UEM Kolkata vary by program. For undergraduate courses like B.Tech, candidates need to have completed 10+2 with specific subject requirements and must qualify for the IEMJEE or other accepted exams. For MBA, a valid score in CAT, MAT, or WBJEMAT is required, followed by GD and a personal interview. Applicants should check eligibility and apply through the UEM Kolkata official website."),
    ("what are the criteria to apply", "admission_general", "Admission requirements at UEM Kolkata vary by program. For undergraduate courses like B.Tech, candidates need to have completed 10+2 with specific subject requirements and must qualify for the IEMJEE or other accepted exams. For MBA, a valid score in CAT, MAT, or WBJEMAT is required, followed by GD and a personal interview. Applicants should check eligibility and apply through the UEM Kolkata official website."),
    ("can you tell me the application requirements", "admission_general", "Admission requirements at UEM Kolkata vary by program. For undergraduate courses like B.Tech, candidates need to have completed 10+2 with specific subject requirements and must qualify for the IEMJEE or other accepted exams. For MBA, a valid score in CAT, MAT, or WBJEMAT is required, followed by GD and a personal interview. Applicants should check eligibility and apply through the UEM Kolkata official website."),
    ("what do I need to get into uem kolkata", "admission_general", "Admission requirements at UEM Kolkata vary by program. For undergraduate courses like B.Tech, candidates need to have completed 10+2 with specific subject requirements and must qualify for the IEMJEE or other accepted exams. For MBA, a valid score in CAT, MAT, or WBJEMAT is required, followed by GD and a personal interview. Applicants should check eligibility and apply through the UEM Kolkata official website."),
    ("admission procedure", "admission_general", "Admission requirements at UEM Kolkata vary by program. For undergraduate courses like B.Tech, candidates need to have completed 10+2 with specific subject requirements and must qualify for the IEMJEE or other accepted exams. For MBA, a valid score in CAT, MAT, or WBJEMAT is required, followed by GD and a personal interview. Applicants should check eligibility and apply through the UEM Kolkata official website."),
    ("how do i apply", "admission_general", "Admission requirements at UEM Kolkata vary by program. For undergraduate courses like B.Tech, candidates need to have completed 10+2 with specific subject requirements and must qualify for the IEMJEE or other accepted exams. For MBA, a valid score in CAT, MAT, or WBJEMAT is required, followed by GD and a personal interview. Applicants should check eligibility and apply through the UEM Kolkata official website."),

    # admission_selection
    ("What selection criteria does UEM Kolkata follow for admissions?", "admission_selection", "For B.Tech, BBA, and BCA, selection is based on IEMJEE scores. MBA admissions involve GD and PI rounds for shortlisted candidates, and a final merit list is prepared based on performance."),
    ("how are students selected", "admission_selection", "For B.Tech, BBA, and BCA, selection is based on IEMJEE scores. MBA admissions involve GD and PI rounds for shortlisted candidates, and a final merit list is prepared based on performance."),
    ("is there an entrance exam", "admission_selection", "For B.Tech, BBA, and BCA, selection is based on IEMJEE scores. MBA admissions involve GD and PI rounds for shortlisted candidates, and a final merit list is prepared based on performance."),
    ("what is the selection process", "admission_selection", "For B.Tech, BBA, and BCA, selection is based on IEMJEE scores. MBA admissions involve GD and PI rounds for shortlisted candidates, and a final merit list is prepared based on performance."),
    ("do you accept iemjee", "admission_selection", "For B.Tech, BBA, and BCA, selection is based on IEMJEE scores. MBA admissions involve GD and PI rounds for shortlisted candidates, and a final merit list is prepared based on performance."),
    ("merit list and selection details", "admission_selection", "For B.Tech, BBA, and BCA, selection is based on IEMJEE scores. MBA admissions involve GD and PI rounds for shortlisted candidates, and a final merit list is prepared based on performance."),

    # admission_international
    ("What is the application process for international students at UEM Kolkata?", "admission_international", "International applicants must submit academic transcripts and English proficiency test scores if applicable. Details about international admissions can be found on the UEM Kolkata website."),
    ("can foreign students apply", "admission_international", "International applicants must submit academic transcripts and English proficiency test scores if applicable. Details about international admissions can be found on the UEM Kolkata website."),
    ("international admission requirements", "admission_international", "International applicants must submit academic transcripts and English proficiency test scores if applicable. Details about international admissions can be found on the UEM Kolkata website."),
    ("overseas student application", "admission_international", "International applicants must submit academic transcripts and English proficiency test scores if applicable. Details about international admissions can be found on the UEM Kolkata website."),
    ("nri quota or foreign applications", "admission_international", "International applicants must submit academic transcripts and English proficiency test scores if applicable. Details about international admissions can be found on the UEM Kolkata website."),

    # courses
    ("Can you tell me about the undergraduate courses offered at UEM Kolkata?", "courses", "UEM Kolkata provides various undergraduate courses in Engineering (e.g., Computer Science, Electronics), Management (BBA), Law (BBA LLB), and more. These programs are designed to provide comprehensive education in each field, with opportunities for specialization and industry-relevant training."),
    ("what courses are there?", "courses", "UEM Kolkata provides various undergraduate courses in Engineering (e.g., Computer Science, Electronics), Management (BBA), Law (BBA LLB), and more. These programs are designed to provide comprehensive education in each field, with opportunities for specialization and industry-relevant training."),
    ("what programs do you offer?", "courses", "UEM Kolkata provides various undergraduate courses in Engineering (e.g., Computer Science, Electronics), Management (BBA), Law (BBA LLB), and more. These programs are designed to provide comprehensive education in each field, with opportunities for specialization and industry-relevant training."),
    ("list of degrees and programs", "courses", "UEM Kolkata provides various undergraduate courses in Engineering (e.g., Computer Science, Electronics), Management (BBA), Law (BBA LLB), and more. These programs are designed to provide comprehensive education in each field, with opportunities for specialization and industry-relevant training."),
    ("do you have computer science engineering", "courses", "UEM Kolkata provides various undergraduate courses in Engineering (e.g., Computer Science, Electronics), Management (BBA), Law (BBA LLB), and more. These programs are designed to provide comprehensive education in each field, with opportunities for specialization and industry-relevant training."),
    ("what can i study at uem", "courses", "UEM Kolkata provides various undergraduate courses in Engineering (e.g., Computer Science, Electronics), Management (BBA), Law (BBA LLB), and more. These programs are designed to provide comprehensive education in each field, with opportunities for specialization and industry-relevant training."),
    ("btech and mba courses", "courses", "UEM Kolkata provides various undergraduate courses in Engineering (e.g., Computer Science, Electronics), Management (BBA), Law (BBA LLB), and more. These programs are designed to provide comprehensive education in each field, with opportunities for specialization and industry-relevant training."),

    # program_details (btech specific)
    ("What is the seat intake for the B.Tech program at UEM Kolkata?", "program_details", "The B.Tech program has several branches, with the Computer Science branch having the highest intake of 300 seats. Other branches like Electronics and Communication Engineering and Mechanical Engineering have around 30-120 seats. The course fees for B.Tech range from INR 5.6 - 5.9 lakhs for the entire program."),
    ("how many seats in btech", "program_details", "The B.Tech program has several branches, with the Computer Science branch having the highest intake of 300 seats. Other branches like Electronics and Communication Engineering and Mechanical Engineering have around 30-120 seats. The course fees for B.Tech range from INR 5.6 - 5.9 lakhs for the entire program."),
    ("what is the fee structure for btech", "program_details", "The B.Tech program has several branches, with the Computer Science branch having the highest intake of 300 seats. Other branches like Electronics and Communication Engineering and Mechanical Engineering have around 30-120 seats. The course fees for B.Tech range from INR 5.6 - 5.9 lakhs for the entire program."),
    ("btech fees and intake", "program_details", "The B.Tech program has several branches, with the Computer Science branch having the highest intake of 300 seats. Other branches like Electronics and Communication Engineering and Mechanical Engineering have around 30-120 seats. The course fees for B.Tech range from INR 5.6 - 5.9 lakhs for the entire program."),
    ("engineering seats capacity", "program_details", "The B.Tech program has several branches, with the Computer Science branch having the highest intake of 300 seats. Other branches like Electronics and Communication Engineering and Mechanical Engineering have around 30-120 seats. The course fees for B.Tech range from INR 5.6 - 5.9 lakhs for the entire program."),
    
    # faculty
    ("Who are the faculty members at UEM Kolkata?", "faculty", "The faculty at UEM Kolkata consists of experienced professionals and academicians. Information about individual faculty members, including their academic backgrounds and areas of research, can be found on the university’s official faculty webpage."),
    ("tell me about the teachers", "faculty", "The faculty at UEM Kolkata consists of experienced professionals and academicians. Information about individual faculty members, including their academic backgrounds and areas of research, can be found on the university’s official faculty webpage."),
    ("how is the teaching staff", "faculty", "The faculty at UEM Kolkata consists of experienced professionals and academicians. Information about individual faculty members, including their academic backgrounds and areas of research, can be found on the university’s official faculty webpage."),
    ("professors and educators", "faculty", "The faculty at UEM Kolkata consists of experienced professionals and academicians. Information about individual faculty members, including their academic backgrounds and areas of research, can be found on the university’s official faculty webpage."),
    ("is the faculty good", "faculty", "The faculty at UEM Kolkata consists of experienced professionals and academicians. Information about individual faculty members, including their academic backgrounds and areas of research, can be found on the university’s official faculty webpage."),

    # placement_record
    ("What is the placement record of UEM Kolkata?", "placement_record", "UEM Kolkata has a strong placement record, with students securing roles in top companies. In 2022, the highest package offered was INR 72 LPA, with recruiters including Cognizant, Infosys, Byjus, PwC, Wipro, and McAfee. The average CTC stood at INR 8.83 LPA for the year."),
    ("how are the placements", "placement_record", "UEM Kolkata has a strong placement record, with students securing roles in top companies. In 2022, the highest package offered was INR 72 LPA, with recruiters including Cognizant, Infosys, Byjus, PwC, Wipro, and McAfee. The average CTC stood at INR 8.83 LPA for the year."),
    ("what is the highest package", "placement_record", "UEM Kolkata has a strong placement record, with students securing roles in top companies. In 2022, the highest package offered was INR 72 LPA, with recruiters including Cognizant, Infosys, Byjus, PwC, Wipro, and McAfee. The average CTC stood at INR 8.83 LPA for the year."),
    ("average salary and ctc", "placement_record", "UEM Kolkata has a strong placement record, with students securing roles in top companies. In 2022, the highest package offered was INR 72 LPA, with recruiters including Cognizant, Infosys, Byjus, PwC, Wipro, and McAfee. The average CTC stood at INR 8.83 LPA for the year."),
    ("do students get jobs easily", "placement_record", "UEM Kolkata has a strong placement record, with students securing roles in top companies. In 2022, the highest package offered was INR 72 LPA, with recruiters including Cognizant, Infosys, Byjus, PwC, Wipro, and McAfee. The average CTC stood at INR 8.83 LPA for the year."),
    ("placement stats", "placement_record", "UEM Kolkata has a strong placement record, with students securing roles in top companies. In 2022, the highest package offered was INR 72 LPA, with recruiters including Cognizant, Infosys, Byjus, PwC, Wipro, and McAfee. The average CTC stood at INR 8.83 LPA for the year."),

    # placement_recruiters
    ("Who are the top recruiters at UEM Kolkata placements?", "placement_recruiters", "Major recruiters at UEM Kolkata include Cognizant, Infosys, PwC, Byjus, and McAfee, which frequently participate in campus placement drives, offering multiple roles across departments."),
    ("which companies visit for placements", "placement_recruiters", "Major recruiters at UEM Kolkata include Cognizant, Infosys, PwC, Byjus, and McAfee, which frequently participate in campus placement drives, offering multiple roles across departments."),
    ("top hiring companies", "placement_recruiters", "Major recruiters at UEM Kolkata include Cognizant, Infosys, PwC, Byjus, and McAfee, which frequently participate in campus placement drives, offering multiple roles across departments."),
    ("who recruits from uem", "placement_recruiters", "Major recruiters at UEM Kolkata include Cognizant, Infosys, PwC, Byjus, and McAfee, which frequently participate in campus placement drives, offering multiple roles across departments."),
    ("mass recruiters and mnc", "placement_recruiters", "Major recruiters at UEM Kolkata include Cognizant, Infosys, PwC, Byjus, and McAfee, which frequently participate in campus placement drives, offering multiple roles across departments."),

    # scholarships
    ("Are there scholarships available at UEM Kolkata?", "scholarships", "Merit-based scholarships are available for both UG and PG students at UEM Kolkata. Scholarships can cover up to 100% of the tuition fee depending on academic performance. A 100% scholarship is offered to students scoring 95% or above in 12th-grade board exams, while other tiers provide 50% and 25% fee coverage."),
    ("do you offer scholarships", "scholarships", "Merit-based scholarships are available for both UG and PG students at UEM Kolkata. Scholarships can cover up to 100% of the tuition fee depending on academic performance. A 100% scholarship is offered to students scoring 95% or above in 12th-grade board exams, while other tiers provide 50% and 25% fee coverage."),
    ("can i get financial aid or fee waiver", "scholarships", "Merit-based scholarships are available for both UG and PG students at UEM Kolkata. Scholarships can cover up to 100% of the tuition fee depending on academic performance. A 100% scholarship is offered to students scoring 95% or above in 12th-grade board exams, while other tiers provide 50% and 25% fee coverage."),
    ("merit based scholarship criteria", "scholarships", "Merit-based scholarships are available for both UG and PG students at UEM Kolkata. Scholarships can cover up to 100% of the tuition fee depending on academic performance. A 100% scholarship is offered to students scoring 95% or above in 12th-grade board exams, while other tiers provide 50% and 25% fee coverage."),
    ("concession in fees", "scholarships", "Merit-based scholarships are available for both UG and PG students at UEM Kolkata. Scholarships can cover up to 100% of the tuition fee depending on academic performance. A 100% scholarship is offered to students scoring 95% or above in 12th-grade board exams, while other tiers provide 50% and 25% fee coverage."),

    # infrastructure
    ("Can you provide information about UEM Kolkata campus infrastructure?", "infrastructure", "Spread over 46 acres, the UEM Kolkata campus includes modern classrooms, labs, sports fields, and residential facilities. The library is open 24/7, with a collection of over 9000 books to support academic and research needs."),
    ("how big is the campus", "infrastructure", "Spread over 46 acres, the UEM Kolkata campus includes modern classrooms, labs, sports fields, and residential facilities. The library is open 24/7, with a collection of over 9000 books to support academic and research needs."),
    ("tell me about the labs and library", "infrastructure", "Spread over 46 acres, the UEM Kolkata campus includes modern classrooms, labs, sports fields, and residential facilities. The library is open 24/7, with a collection of over 9000 books to support academic and research needs."),
    ("is the infrastructure good", "infrastructure", "Spread over 46 acres, the UEM Kolkata campus includes modern classrooms, labs, sports fields, and residential facilities. The library is open 24/7, with a collection of over 9000 books to support academic and research needs."),
    ("campus size and facilities", "infrastructure", "Spread over 46 acres, the UEM Kolkata campus includes modern classrooms, labs, sports fields, and residential facilities. The library is open 24/7, with a collection of over 9000 books to support academic and research needs."),

    # sports
    ("Tell me about the sports facilities at UEM Kolkata.", "sports", "UEM Kolkata promotes physical fitness through facilities for sports like football, cricket, and basketball. Students have access to well-maintained fields, gym equipment, and organized tournaments throughout the year."),
    ("do you have a football field or cricket ground", "sports", "UEM Kolkata promotes physical fitness through facilities for sports like football, cricket, and basketball. Students have access to well-maintained fields, gym equipment, and organized tournaments throughout the year."),
    ("are there sports and gym facilities", "sports", "UEM Kolkata promotes physical fitness through facilities for sports like football, cricket, and basketball. Students have access to well-maintained fields, gym equipment, and organized tournaments throughout the year."),
    ("can we play basketball", "sports", "UEM Kolkata promotes physical fitness through facilities for sports like football, cricket, and basketball. Students have access to well-maintained fields, gym equipment, and organized tournaments throughout the year."),
    ("extracurricular sports activities", "sports", "UEM Kolkata promotes physical fitness through facilities for sports like football, cricket, and basketball. Students have access to well-maintained fields, gym equipment, and organized tournaments throughout the year."),

    # campus_life
    ("What is the campus life like at UEM Kolkata?", "campus_life", "UEM Kolkata encourages students to participate in clubs and societies. Annual events include cultural fests, technical fests, and sports meets that allow students to showcase their talents and engage with the campus community."),
    ("how is the student life", "campus_life", "UEM Kolkata encourages students to participate in clubs and societies. Annual events include cultural fests, technical fests, and sports meets that allow students to showcase their talents and engage with the campus community."),
    ("are there clubs and societies", "campus_life", "UEM Kolkata encourages students to participate in clubs and societies. Annual events include cultural fests, technical fests, and sports meets that allow students to showcase their talents and engage with the campus community."),
    ("what do students do for fun", "campus_life", "UEM Kolkata encourages students to participate in clubs and societies. Annual events include cultural fests, technical fests, and sports meets that allow students to showcase their talents and engage with the campus community."),

    # events
    ("What is the annual cultural festival at UEM Kolkata?", "events", "UEM Kolkata hosts a vibrant cultural festival, Ecstatia, that includes events like dance performances, music competitions, and creative arts exhibitions, providing a platform for students to display their talents."),
    ("do you have tech fests or cultural fests", "events", "UEM Kolkata hosts a vibrant cultural festival, Ecstatia, that includes events like dance performances, music competitions, and creative arts exhibitions, providing a platform for students to display their talents."),
    ("what is ecstatia", "events", "UEM Kolkata hosts a vibrant cultural festival, Ecstatia, that includes events like dance performances, music competitions, and creative arts exhibitions, providing a platform for students to display their talents."),
    ("college fest details", "events", "UEM Kolkata hosts a vibrant cultural festival, Ecstatia, that includes events like dance performances, music competitions, and creative arts exhibitions, providing a platform for students to display their talents."),
    ("dance and music events", "events", "UEM Kolkata hosts a vibrant cultural festival, Ecstatia, that includes events like dance performances, music competitions, and creative arts exhibitions, providing a platform for students to display their talents."),

    # hostel_facilities
    ("Can you provide information about hostel facilities at UEM Kolkata?", "hostel_facilities", "Separate hostel facilities for boys and girls are available at UEM Kolkata. Rooms are well-maintained, and students receive meals three times a day. Hostels are equipped with common areas and recreational facilities to support student life."),
    ("are there hostels for boys and girls", "hostel_facilities", "Separate hostel facilities for boys and girls are available at UEM Kolkata. Rooms are well-maintained, and students receive meals three times a day. Hostels are equipped with common areas and recreational facilities to support student life."),
    ("how is the hostel food and rooms", "hostel_facilities", "Separate hostel facilities for boys and girls are available at UEM Kolkata. Rooms are well-maintained, and students receive meals three times a day. Hostels are equipped with common areas and recreational facilities to support student life."),
    ("pg or accommodation options", "hostel_facilities", "Separate hostel facilities for boys and girls are available at UEM Kolkata. Rooms are well-maintained, and students receive meals three times a day. Hostels are equipped with common areas and recreational facilities to support student life."),
    ("do you provide meals in hostel", "hostel_facilities", "Separate hostel facilities for boys and girls are available at UEM Kolkata. Rooms are well-maintained, and students receive meals three times a day. Hostels are equipped with common areas and recreational facilities to support student life."),

    # hostel_allotment
    ("What is the process for hostel allotment at UEM Kolkata?", "hostel_allotment", "Hostel allotment considers factors like distance from the campus, availability, and student preferences. The hostel office can provide specific guidelines and application details."),
    ("how to get a hostel room", "hostel_allotment", "Hostel allotment considers factors like distance from the campus, availability, and student preferences. The hostel office can provide specific guidelines and application details."),
    ("who gets the hostel first", "hostel_allotment", "Hostel allotment considers factors like distance from the campus, availability, and student preferences. The hostel office can provide specific guidelines and application details."),
    ("hostel application process", "hostel_allotment", "Hostel allotment considers factors like distance from the campus, availability, and student preferences. The hostel office can provide specific guidelines and application details."),
]



import nltk
from nltk.corpus import stopwords
import string
import joblib
import os

# Download required NLTK resources
nltk.download("punkt", quiet=True)
nltk.download("stopwords", quiet=True)
nltk.download("wordnet", quiet=True)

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

# Load the model
try:
    model_path = os.path.join(os.path.dirname(__file__), "model.pkl")
    best_model, category_to_response = joblib.load(model_path)
except FileNotFoundError:
    print("Warning: model.pkl not found. Please run train.py first.")
    best_model, category_to_response = None, {}

# Chatbot function
def chatbot(query):
    if best_model is None:
        return "Model not initialized. Please train the model first."
        
    preprocessed_query = preprocess_text(query)
    category = best_model.predict([preprocessed_query])[0]
    
    response = category_to_response.get(category, "I'm sorry, I couldn't find an answer to your question.")

    return response
