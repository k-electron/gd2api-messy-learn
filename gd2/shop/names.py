"""The words about the customers: first names, jobs, places, and the backstories. Sentences only state what `people.py` has produced;
tests/test_people.py reads them back.

First names by sex, birth cohort and broad background. Written from memory of the public US lists of common baby names, in rough order of
frequency; the weights are ours. No surnames anywhere, and nobody real is meant."""

from __future__ import annotations

import re
from collections.abc import Mapping
from datetime import date
from random import Random
from typing import Any

from .types import Person

# Cohort -> names, most common first. Cohorts are named by their first year.
WOMEN = {
    1920: "Mary Betty Dorothy Barbara Patricia Shirley Joan Margaret Helen Nancy Carol Virginia Doris Ruth Marilyn Jean Beverly Joyce Martha "
          "Lois Norma Phyllis Donna Janet Alice Evelyn Elizabeth Gloria Judith Peggy Marjorie Rose Eleanor Arlene Sally Anna Roberta June "
          "Carolyn Lorraine Audrey Geraldine Elaine Wilma Bonnie Rita Marlene Jo Faye Yvonne",
    1945: "Linda Mary Barbara Patricia Susan Sandra Carol Nancy Sharon Judith Karen Donna Kathleen Margaret Diane Janet Joyce Carolyn Judy "
          "Shirley Betty Cheryl Gloria Christine Janice Elizabeth Pamela Virginia Beverly Bonnie Peggy Catherine Connie Brenda Joan Ruth Rose "
          "Marilyn Elaine Jane Ann Gail Marsha Jean Rita Suzanne Charlotte Paula Ellen Sherry Dianne Kathy Glenda Sheila Phyllis",
    1955: "Mary Linda Susan Patricia Deborah Debra Barbara Karen Nancy Donna Cynthia Pamela Sandra Kathleen Sharon Brenda Diane Carol Cheryl "
          "Janet Kathy Elizabeth Margaret Janice Denise Judy Peggy Rebecca Theresa Christine Beverly Laura Catherine Teresa Connie Gail "
          "Rhonda Robin Lori Joyce Ann Jane Terri Ellen Vicki Paula Martha Anne Sheila Debbie Joanne Jo Rita Maureen Wanda Bonnie",
    1965: "Lisa Mary Karen Susan Kimberly Patricia Donna Linda Cynthia Tammy Deborah Lori Pamela Sandra Laura Michelle Elizabeth Teresa "
          "Barbara Brenda Sharon Angela Julie Tina Cheryl Robin Debra Dawn Denise Nancy Rhonda Theresa Kelly Christine Jacqueline Maria "
          "Paula Wendy Carol Diane Rebecca Tracy Jill Carolyn Stacey Melissa Beth Sheila Renee Kathleen Annette Regina Gina Michele Suzanne "
          "Heidi Andrea Monica Kristin Jennifer Leslie Holly Colleen",
    1975: "Jennifer Amy Melissa Michelle Kimberly Lisa Angela Heather Stephanie Nicole Jessica Elizabeth Rebecca Kelly Mary Christina "
          "Laura Julie Sarah Christine Tammy Karen Tracy Susan Andrea Erin Amanda Dawn Tina Shannon April Rachel Wendy Maria Monica Patricia "
          "Crystal Stacy Jamie Carrie Holly Tara Danielle Jill Kristin Denise Melanie Heidi Gina Stacey Theresa Kristen Katherine Tonya "
          "Dana Renee Kerry Leslie Christy Misty Sherry Megan Kathryn",
    1985: "Jessica Jennifer Amanda Ashley Sarah Stephanie Melissa Nicole Elizabeth Heather Tiffany Michelle Amber Megan Rachel Amy Lauren "
          "Kimberly Christina Brittany Crystal Rebecca Laura Danielle Emily Samantha Angela Erin Kelly Sara Lisa Katherine Andrea Jamie "
          "Mary Erica Courtney Kristen Shannon April Katie Lindsay Kristin Lindsey Christine Alicia Vanessa Maria Kathryn Allison Julie "
          "Anna Tara Kayla Natalie Holly Monica Jacqueline Leah Cassandra Whitney Krista Bethany Kelsey",
    1995: "Jessica Ashley Emily Samantha Sarah Taylor Hannah Brittany Amanda Elizabeth Kayla Rachel Megan Alexis Lauren Stephanie Courtney "
          "Jennifer Nicole Alyssa Victoria Danielle Amber Morgan Rebecca Jasmine Brianna Katherine Alexandra Madison Kelsey Emma Haley Abigail "
          "Olivia Anna Shelby Allison Sydney Kaitlyn Natalie Erin Vanessa Melissa Maria Christina Mary Marissa Jordan Paige Savannah Sara "
          "Michelle Chelsea Katelyn Tiffany Caroline Mackenzie Cassidy Erica Andrea Julia Kimberly Bailey Molly Leah",
    2003: "Emily Madison Emma Olivia Hannah Abigail Isabella Samantha Elizabeth Ashley Alexis Sarah Sophia Alyssa Grace Ava Taylor Brianna "
          "Lauren Chloe Natalie Kayla Jessica Anna Victoria Mia Hailey Sydney Jasmine Julia Morgan Destiny Rachel Ella Kaitlyn Megan "
          "Katherine Savannah Jennifer Alexandra Allison Haley Maria Kaylee Lily Makayla Brooke Mackenzie Nicole Addison Stephanie Lillian "
          "Andrea Zoe Faith Kimberly Madeline Alexa Katelyn Gabriella Gabrielle Trinity Amanda Kylie Mary Paige Riley Jenna Autumn Bailey",
    2013: "Emma Olivia Sophia Isabella Ava Mia Abigail Emily Charlotte Madison Elizabeth Amelia Evelyn Ella Chloe Harper Avery Sofia Grace "
          "Addison Victoria Lily Natalie Aubrey Lillian Zoey Hannah Layla Brooklyn Scarlett Zoe Camila Samantha Riley Leah Aria Savannah "
          "Audrey Anna Allison Gabriella Claire Hailey Penelope Aaliyah Sarah Nevaeh Kaylee Stella Mila Nora Ellie Bella Lucy Violet Hazel "
          "Aurora Paisley Skylar Piper Ruby Eva Naomi Ivy Eleanor Luna Willow Isla Nova Emilia Everly Gianna Josephine",
}
MEN = {
    1920: "Robert James John William Richard Charles Donald George Thomas Joseph David Edward Ronald Paul Kenneth Frank Raymond Jack Harold "
          "Billy Gerald Walter Jerry Joe Eugene Henry Bobby Arthur Carl Larry Ralph Albert Willie Fred Wayne Lawrence Howard Ernest Roy "
          "Norman Earl Marvin Leonard Stanley Gene Clarence Melvin Leroy Bernard Glenn",
    1945: "James Robert John William Richard David Charles Thomas Michael Ronald Larry Donald Joseph Gary George Kenneth Paul Edward Jerry "
          "Dennis Frank Daniel Raymond Roger Stephen Gerald Walter Harold Steven Douglas Lawrence Terry Wayne Arthur Jack Carl Henry Willie "
          "Bruce Joe Peter Billy Roy Ralph Anthony Jimmy Albert Bobby Eugene Johnny Fred Harry Howard Louis Philip Glenn Alan Leonard",
    1955: "James Robert Michael John David William Richard Thomas Mark Charles Steven Gary Joseph Donald Ronald Kenneth Paul Larry Daniel "
          "Stephen Dennis Timothy Edward Jeffrey George Gregory Kevin Douglas Terry Anthony Jerry Bruce Randy Brian Frank Scott Roger "
          "Raymond Peter Patrick Keith Lawrence Wayne Danny Alan Gerald Ricky Carl Christopher Dale Walter Craig Willie Johnny Arthur Steve "
          "Joe Randall Russell Jack Henry Harold Roy Andrew Philip Ralph Billy Glenn Stanley",
    1965: "Michael John David James Robert William Mark Richard Thomas Jeffrey Steven Joseph Timothy Kevin Scott Brian Charles Paul Daniel "
          "Christopher Kenneth Anthony Gregory Ronald Donald Gary Stephen Eric Edward Douglas Todd Patrick George Keith Larry Matthew Terry "
          "Andrew Dennis Randy Jerry Peter Frank Craig Raymond Jeffery Bruce Rodney Mike Roger Tony Ricky Steve Jeff Troy Alan Carl Danny "
          "Russell Chris Bryan Wayne Glenn Darren Sean Joel",
    1975: "Michael Christopher Jason David James John Robert Brian William Matthew Joseph Daniel Kevin Eric Jeffrey Richard Scott Mark "
          "Steven Thomas Timothy Anthony Charles Joshua Ryan Jeremy Paul Andrew Gregory Chad Kenneth Jonathan Stephen Shawn Aaron Adam "
          "Patrick Justin Sean Edward Todd Donald Ronald Benjamin Keith Bryan Gary Jose Nathan Douglas Brandon Nicholas George Travis Peter "
          "Craig Bradley Larry Dennis Shane Raymond Troy Jerry Samuel Frank Jesse Jeffery Juan Terry Corey Phillip Marcus Derrick Rodney Joel",
    1985: "Michael Christopher Matthew Joshua David James Daniel Robert John Joseph Jason Justin Andrew Ryan William Brian Brandon Jonathan "
          "Nicholas Anthony Eric Adam Kevin Thomas Steven Timothy Richard Jeremy Jeffrey Kyle Benjamin Aaron Charles Mark Jacob Stephen "
          "Patrick Scott Nathan Paul Sean Travis Zachary Dustin Gregory Kenneth Jose Tyler Jesse Alexander Bryan Samuel Derek Bradley Chad "
          "Shawn Edward Jared Cody Jordan Peter Corey Keith Marcus Juan Donald Joel Shane Phillip Brett Ronald George Antonio Raymond",
    1995: "Michael Christopher Matthew Joshua Jacob Nicholas Andrew Daniel Tyler Joseph Brandon David James Ryan John Zachary Justin William "
          "Anthony Robert Jonathan Austin Alexander Kyle Kevin Thomas Cody Jordan Eric Benjamin Aaron Christian Samuel Dylan Steven Brian "
          "Jose Timothy Nathan Adam Richard Patrick Charles Sean Jason Cameron Jeremy Mark Stephen Jesse Juan Alex Travis Jeffrey Ian Caleb "
          "Luis Connor Evan Trevor Logan Hunter Jared Luke Devin Mason Garrett Seth Marcus Bryan Dakota Taylor Gabriel Ethan Isaac Noah",
    2003: "Jacob Michael Joshua Matthew Ethan Andrew Daniel Anthony Christopher Joseph William Alexander Ryan David Nicholas Tyler James John "
          "Jonathan Nathan Samuel Christian Noah Dylan Benjamin Logan Brandon Gabriel Zachary Jose Elijah Angel Kevin Jack Caleb Justin "
          "Austin Evan Robert Thomas Luke Mason Aidan Jackson Isaiah Jordan Gavin Connor Aiden Isaac Jason Cameron Hunter Jayden Juan Charles "
          "Aaron Lucas Luis Owen Landon Diego Brian Adam Adrian Kyle Eric Ian Nathaniel Carlos Alex Bryan Jesus Julian Sean Carter Hayden "
          "Jeremiah Cole Brayden Wyatt Chase Steven Timothy Dominic Sebastian Xavier Jaden Jesse Devin Seth",
    2013: "Noah Liam Jacob Mason William Ethan Michael Alexander Jayden Daniel Elijah Aiden James Benjamin Matthew Jackson Logan David Anthony "
          "Joseph Joshua Andrew Lucas Gabriel Samuel Christopher John Dylan Isaac Ryan Nathan Carter Caleb Luke Christian Hunter Henry Owen "
          "Landon Jack Wyatt Jonathan Eli Isaiah Sebastian Jaxon Julian Brayden Gavin Levi Aaron Oliver Jordan Nicholas Evan Connor Charles "
          "Jeremiah Cameron Adrian Thomas Robert Tyler Colton Austin Jace Angel Dominic Josiah Asher Leo Lincoln Hudson Ezra Mateo Theodore "
          "Maverick Miles Everett Silas Kai Rowan",
}
# Names that are more common in one group than elsewhere: (women, men) for those born before and after 1975.
SPECIAL: dict[str, tuple[tuple[str, str], tuple[str, str]]] = {
    "black": ((("Gloria Yvonne Vanessa Denise Jacqueline Angela Sheila Regina Wanda Yolanda Valerie Stephanie Cassandra Annette Darlene Bernice Ernestine "
               "Bettye Loretta Earlene Rosa Felicia Charlene Tonya Sonya Beverly Mildred Hattie"),
               ("Willie Reginald Tyrone Curtis Darryl Clarence Leroy Cedric Maurice Calvin Alvin Vernon Otis Nathaniel Dwight Jerome Marvin Clifton "
               "Cornelius Roosevelt Lamont Terrence Melvin Isaac Percy Byron")),
              (("Jasmine Ebony Latoya Keisha Tamika Kiara Aaliyah Imani Destiny Tiara Raven Jada Kierra Shanice Latasha Monique Candace Tanisha "
               "Dominique Janelle Nia Precious Brianna Alexis Kenya Asia Diamond Deja Ciara Tasha Shante Zaria"),
               ("Darius Terrence Andre Marcus Malik Jamal Tyrone Demetrius DeAndre Jalen Isaiah Xavier Terrell Marquis Trevon Antoine Maurice Lamar "
               "Kendrick Desmond Tyree Malcolm Elijah Jermaine Devonte Corey Rashad Donte Quinton Darnell Khalil Jaylen"))),
    "hispanic": ((("Maria Rosa Ana Carmen Gloria Martha Teresa Guadalupe Margarita Silvia Leticia Patricia Irma Elena Juana Alicia Blanca Yolanda "
                  "Norma Esperanza Sonia Luz Rosario Josefina Norma Lourdes Mercedes Olga Raquel Graciela Socorro Dolores Consuelo Elsa"),
                  ("Jose Juan Luis Carlos Jesus Manuel Francisco Jorge Antonio Miguel Roberto Pedro Raul Ramon Mario Ricardo Rafael Fernando Hector "
                  "Javier Sergio Arturo Alfredo Ruben Enrique Armando Salvador Ernesto Gilberto Guillermo Julio Gerardo Rene Felipe Rodolfo")),
                 (("Maria Vanessa Gabriela Daniela Karina Alejandra Diana Stephanie Andrea Mariana Valeria Jessica Veronica Yesenia Marisol Ana "
                  "Leslie Karla Jasmine Natalia Ximena Camila Paola Fernanda Adriana Claudia Brenda Cynthia Laura Itzel Jocelyn Esmeralda Liliana "
                  "Elizabeth Monica Sandra Erika Viviana Marisela Selena Yadira Lucia Nayeli"),
                  ("Jose Luis Juan Carlos Jesus Miguel Jorge Alejandro Daniel Diego Victor Eduardo Angel Oscar Fernando Edgar Ivan Javier Cesar Marco "
                  "Adrian Ricardo Omar Hector Andres Mario Sergio Alexis Santiago Mateo Emilio Rafael Erick Gerardo Julio Christian Kevin David "
                  "Ruben Hugo Alan Joel Saul Israel Abraham Gustavo Cristian"))),
    "south_asian": (("Sunita Anita Usha Rekha Meena Asha Nirmala Lata Shobha Kavita Geeta Sudha Rani Farida Nasreen Shanti Bharati Jaya",
                     "Rajesh Suresh Ramesh Anil Vijay Ashok Sanjay Ravi Mahesh Dinesh Mukesh Prakash Harish Arun Naveed Imran Tariq Gurpreet Mohan"),
                    ("Priya Neha Pooja Anjali Divya Shreya Swati Deepika Kavya Ayesha Sana Harpreet Nisha Aditi Riya Sneha Lakshmi Meera Fatima Ananya",
                     ("Amit Rahul Rohit Vikram Arjun Karthik Nikhil Sandeep Praveen Anand Ankit Varun Kiran Siddharth Bilal Usman Manpreet Rohan Aditya "
                     "Srinivas Akash Neil"))),
    "chinese": (("Mei Li Ying Xiu Hong Ping Lily Grace Helen Amy Susan Nancy Jenny Hua", "Wei Jian Ming David Peter Henry Guo Tony James Jun Kwok"),
                ("Jing Yan Xin Emily Michelle Vivian Jessica Yi Tiffany Cindy Tina Angela Yuting Christine Xiaoyu",
                 "Wei Kevin Jason Eric Hao Andrew Lei Bo Raymond Jeffrey Yang Alex Albert Chen Zihao")),
    "vietnamese": (("Lan Hoa Mai Huong Thu Kim Nga Phuong Loan Tuyet", "Minh Hung Dung Tuan Thanh Long Hai Quang Son Binh"),
                   ("Linh Trang Thuy Vy Jenny Tiffany Kim Ngoc Thao Kathy Anh", "Kevin Andy Duc Huy Khanh Tommy Vinh Nam Brian Johnny Tri")),
    "korean": (("Young Soon Kyung Grace Esther Sook Mi Hyun", "Sung Young Jae Paul James Kwang Dong"),
               ("Grace Jiyoung Christine Esther Hannah Minji Eunice Sarah Jane", "Daniel Joon David Andrew Minho Eugene Brian Jin Samuel")),
    "japanese": (("Keiko Yoko Michiko Kazuko Akiko Noriko Junko Naomi", "Hiroshi Kenji Takashi Ken George Glenn Akira"),
                 ("Yuki Emi Naomi Kaori Ayumi Mika Erika Hana", "Ken Kenji Daisuke Takeshi Ryan Kai Yuta Brandon")),
    "filipino": (("Maria Rosario Teresita Cristina Imelda Lourdes Corazon Evelyn Marilou Josephine Nenita Rowena Gemma",
                  "Jose Rodrigo Ernesto Danilo Rolando Romeo Renato Edgardo Benjamin Reynaldo Arnel Ferdinand"),
                 ("Maricel Kristine Angelica Jasmine Joanna Michelle Rachelle Czarina Bianca Camille Hazel Nicole",
                  "Mark John Christian Paolo Jericho Ryan Justin Francis Carlo Jonathan Noel Aldrin")),
    "southeast_asian": (("Kim Mai Somchai Sokha Bounmy Pa Mee Srey Nita Dara", "Sokha Bounmy Tou Vang Somsak Chai Dara Kham"),
                        ("Mai Pa Kia Bopha Sophia Lina Malee Yer Amy Kaylee", "Tou Pao Kong Vibol Andy Kevin Tony Sopheak Chue")),
    "arabic": (("Fatima Samira Nadia Amal Salma Hanan Mona Layla Nawal Rima", "Ahmed Mohamed Hassan Khaled Samir Ibrahim Nabil Omar George Elias"),
               ("Fatima Noor Sara Mariam Yasmin Rana Layla Dina Huda Reem", "Mohamed Omar Ali Ahmed Yousef Karim Hassan Mustafa Zaid Rami Tarek")),
    "persian": (("Maryam Shahla Nasrin Mina Fariba Anahit Parvin Soraya", "Reza Hossein Mehdi Armen Farhad Bahram Ali Vartan"),
                ("Sara Niloofar Maryam Ani Shirin Leila Lilit Parisa", "Ali Arash Armen Reza Kamran Tigran Navid Cyrus")),
    "slavic": (("Irina Olga Tatiana Svetlana Galina Halina Ludmila Nina Vera Krystyna", "Vladimir Sergei Alexander Igor Boris Stanislaw Viktor Oleg Jan Andrzej"),
               ("Natalia Anna Olena Yulia Elena Oksana Katarzyna Marta Ekaterina Daria", "Dmitry Andrei Maksim Pavel Alex Piotr Roman Ivan Artem Tomasz")),
    "african": (("Ngozi Grace Abeba Amina Comfort Hiwot Esther Mercy Florence Abena", "Emmanuel Samuel Abdi Kwame Tesfaye Joseph Chukwuma Daniel Moses Yaw"),
                ("Chioma Amina Blessing Hodan Tigist Adaeze Ifeoma Fatou Akosua Ruth Sagal", ("Emeka Tunde Abdullahi Kofi Samuel Dawit Mamadou Chidi Ibrahim "
                 "Daniel Mohamed Femi"))),
    "haitian": (("Marie Rose Mireille Yolette Ghislaine Bernadette Carline Guerda", "Jean Pierre Jacques Wilner Joseph Frantz Emmanuel Serge"),
                ("Marie Nadege Fabiola Widline Roseline Stephanie Daphne Guerline", "Jean Wilson Ricardo Stanley Jimmy Emmanuel Woodley Junior")),
    "portuguese": (("Maria Ana Fatima Rosa Lucia Teresa Helena", "Jose Joao Antonio Manuel Carlos Paulo Luis"),
                   ("Juliana Fernanda Camila Ana Patricia Bruna Larissa Aline", "Lucas Rafael Bruno Thiago Gustavo Felipe Andre Marcelo")),
    "european": (("Maria Giulia Ingrid Monique Eleni Helga Francoise Rosa Christa Ursula Elena Dorina", ("Hans Giuseppe Pierre Nikos Franz Mario Klaus Luca Arben "
                  "Costas Marius")),
                 ("Elena Sophie Chiara Anna Lea Ioana Claire Eleni Katrin", "Marco Stefan Luca Thomas Andrei Matteo Felix Arben Nicolas")),
    "native": (("Mary Linda Rose Wilma Darlene Bernice Lorraine Marlene Verna", "Raymond Leroy Leonard Wilson Harold Ernest Melvin Alvin Kee"),
               ("Shania Tasha Kateri Cheyenne Dakota Sierra Autumn Savannah Marissa Alicia", "Dakota Cody Tyler Shawn Darrell Myron Wyatt Elijah Garrett")),
    "pacific": (("Leilani Mele Sina Lani Malia Losa", "Sione Keoni Tavita Kimo Semisi Junior"),
                ("Malia Leilani Kalani Sina Tiare Ana", "Kai Sione Kainoa Junior Keanu Tama")),
}


def pool(group: str, language: str, foreign: bool) -> tuple[str | None, float]:
    """The special list for a background, and how often it is used instead of the general one."""
    if language in SPECIAL and language != "native":
        return language, 0.9 if foreign else 0.4
    if group == "hispanic":
        return "hispanic", 0.93 if foreign else 0.6
    if group == "asian":
        return "south_asian" if foreign else None, 0.5
    if group in SPECIAL:
        return group, 0.45 if group == "black" else 0.35
    return None, 0.0


def _weighted(rng: Random, names: list[str], flat: float) -> str:
    return rng.choices(names, [1 / (i + flat) for i in range(len(names))])[0]


def _cohort(table: dict[int, str], year: int) -> list[str]:
    return table[max((y for y in table if y <= year), default=1920)].split()


def first_name(rng: Random, sex: str, year: int, group: str = "white", language: str = "english", foreign: bool = False, taken: set[str] | None = None) -> str:
    """A name that is not in `taken`. `sex` is "woman" or "man"."""
    special, how_often = pool(group, language, foreign)
    table = WOMEN if sex == "woman" else MEN
    name = ""
    for _ in range(20):
        if special and rng.random() < how_often:
            name = _weighted(rng, SPECIAL[special][year >= 1975][sex == "man"].split(), 12)
        else:
            name = _weighted(rng, _cohort(table, year + rng.randint(-6, 6)), 22)
        if not taken or not any(name[:3] == t[:3] for t in taken):  # nobody lives with a Sofia and a Sophia
            break
    if taken is not None:
        taken.add(name)
    return name


PETS = ["Bella", "Max", "Luna", "Charlie", "Lucy", "Cooper", "Daisy", "Buddy", "Bailey", "Rocky", "Sadie", "Molly", "Tucker", "Duke", "Bear", "Maggie", "Oliver", "Jack", "Chloe", "Sophie", "Milo", "Stella", "Zoey", "Penny", "Toby", "Lola", "Leo", "Ruby", "Gus", "Oreo", "Shadow", "Pepper", "Smokey", "Simba", "Kitty", "Tiger", "Ginger", "Angel", "Princess", "Cleo", "Mittens", "Biscuit", "Waffles", "Moose", "Hank", "Ollie", "Finn", "Nala", "Willow", "Peanut", "Boots", "Ziggy", "Louie", "Dexter", "Murphy", "Rusty", "Scout", "Winnie", "Rosie", "Olive", "Marley", "Ace", "Zeus", "Thor", "Diesel", "Remi", "Koda", "Hazel", "Otis", "Pickles", "Socks", "Midnight", "Patches", "Whiskers", "Sasha", "Coco", "Roxy", "Harley", "Loki", "Bandit", "Jasper", "Frankie", "Goose", "Clementine", "Beans", "Mochi", "Nacho", "Tilly"]
ILLNESSES = {"pneumonia": 0.14, "gallbladder surgery": 0.13, "a bad infection": 0.14, "heart trouble": 0.14, "an operation": 0.16, "kidney stones": 0.1,
             "a hernia operation": 0.08, "a blood clot": 0.05, "cancer treatment": 0.06}
DEGREES = {1: "high school", 2: "associate degree", 3: "bachelor's degree", 4: "master's degree"}
# Interests that people take up and drop, with the words for them.
HOBBIES = {
    "baking": "baking", "barbecue": "smoking meat on weekends", "gardening": "gardening", "diy": "fixing up the house", "audio": "listening to records",
    "gaming": "video games", "computing": "building computers", "photography": "photography", "running": "running", "cycling": "cycling", "yoga": "yoga",
    "strength": "lifting weights", "hiking": "hiking", "swimming": "swimming laps", "team_sports": "playing in a rec league", "fishing": "fishing", "golf": "golf",
    "fiction": "reading novels", "nonfiction": "reading history", "crafts": "crafts", "painting": "painting", "music_making": "playing an instrument",
    "board_games": "board games", "puzzles": "jigsaw puzzles", "travel": "traveling", "cooking": "cooking", "skincare": "skincare", "coffee": "making good coffee",
    "makeup": "makeup",
}

# --- jobs and places -------------------------------------------------------------------------------------------------

# Census group of occupations -> titles by least schooling (0 no diploma, 1 high school, 2 some college, 3 bachelor's, 4 graduate).
JOBS: dict[str, dict[int, str]] = {
    "MGR": {0: "shift manager at a fast food place|crew lead for a landscaping outfit|store manager at a discount store|restaurant manager",
            2: "property manager|office manager at a dental practice|assistant manager of a hotel|warehouse operations manager",
            3: "project manager for a builder|marketing manager|school administrator|operations manager at a logistics firm|nonprofit program director|product manager"},
    "BUS": {1: "purchasing clerk|claims adjuster|event planner", 3: "human resources specialist|management analyst|recruiter|buyer for a hardware chain|compliance officer"},
    "FIN": {1: "bookkeeper|tax preparer|loan processor", 3: "accountant|financial analyst|credit analyst|auditor for the county"},
    "CMM": {1: "computer support technician|network installer", 2: "help desk lead|web developer|database administrator", 3: "software developer|data analyst|systems administrator|security analyst"},
    "ENG": {1: "drafter|survey technician|engineering technician", 3: "civil engineer|mechanical engineer|electrical engineer|architect|industrial engineer"},
    "SCI": {1: "lab technician|water quality technician", 3: "chemist|environmental scientist|clinical research coordinator|psychologist's research assistant", 4: "psychologist|research biologist|economist"},
    "CMS": {1: "case aide|youth program worker|residential counselor", 3: "social worker|school counselor|substance abuse counselor|probation officer", 4: "family therapist|clinical social worker"},
    "LGL": {1: "legal secretary|court clerk|paralegal", 4: "public defender|estate lawyer|corporate lawyer"},
    "EDU": {0: "classroom aide|daycare worker", 2: "preschool teacher|substitute teacher|library assistant", 3: "third-grade teacher|high school math teacher|special education teacher|middle school science teacher|school librarian",
            4: "community college instructor|elementary school teacher|reading specialist|university lecturer"},
    "ENT": {0: "freelance photographer|floral designer|high school sports coach|merchandise displayer", 3: "graphic designer|copy editor|interior designer|video editor|public relations specialist"},
    "MED": {1: "licensed practical nurse|pharmacy technician|EMT|surgical technician", 2: "registered nurse|dental hygienist|radiology technician|respiratory therapist",
            3: "registered nurse|nurse on a cardiac floor|medical technologist", 4: "physical therapist|nurse practitioner|pharmacist|family doctor|speech therapist|veterinarian"},
    "HLS": {0: "home health aide|nursing assistant|personal care aide", 1: "medical assistant|dental assistant|phlebotomist|massage therapist"},
    "PRT": {0: "security guard|night guard at a warehouse|school crossing guard", 1: "corrections officer|firefighter|police officer|911 dispatcher"},
    "EAT": {0: "line cook|dishwasher|prep cook|barista|server at a diner|school cafeteria worker|bartender|pizza cook"},
    "CLN": {0: "housekeeper at a hotel|janitor at an elementary school|landscaper|house cleaner|groundskeeper|office cleaner"},
    "PRS": {0: "nanny|hair stylist|barber|nail technician|dog groomer|home daycare provider|personal trainer|casino dealer"},
    "SAL": {0: "cashier at a grocery store|retail associate|parts counter clerk|clerk at a gas station", 1: "insurance agent|real estate agent|sales rep for a roofing company|car salesperson",
            3: "account executive|medical sales rep|real estate agent|sales rep for a software company"},
    "OFF": {0: "mail carrier|shipping clerk|stock clerk|receptionist", 1: "customer service rep|administrative assistant|payroll clerk|dispatcher for a trucking company|medical biller|bank teller|front desk clerk at a clinic"},
    "FFF": {0: "farm worker|orchard worker|greenhouse worker|logger|packing shed worker"},
    "CON": {0: "roofer|drywall installer|house painter|concrete finisher|construction laborer|carpenter", 1: "electrician|plumber|heavy equipment operator|pipefitter|tile setter"},
    "EXT": {0: "oil field worker|quarry worker|drill operator"},
    "RPR": {0: "auto mechanic|building maintenance worker|tire shop mechanic", 1: "HVAC technician|diesel mechanic|cable installer|elevator mechanic|aircraft mechanic"},
    "PRD": {0: "machine operator at a plastics plant|meat packer|assembly line worker|welder|baker at a commercial bakery|sewing machine operator|laundry worker",
            1: "machinist|quality inspector at an auto parts plant|water plant operator|print shop operator"},
    "TRN": {0: "forklift driver|delivery driver|warehouse picker|package handler|parking attendant", 1: "truck driver|school bus driver|city bus driver|train conductor|flight attendant"},
    "MIL": {0: "soldier|sailor|airman", 3: "Army officer|Navy officer"},
}

WHERE: dict[tuple[str, str], str] = {
    ("Northeast", "urban"): "in a row house neighborhood in a big Northeastern city|in an old mill city in New England|a few subway stops from downtown in a Northeastern city|in an old steel city in the Northeast|in a port city in the Northeast|in a walk-up neighborhood in a Northeastern city|in a college city in the Northeast",
    ("Northeast", "suburban"): "in a commuter suburb in the Northeast|in a suburb in New England|on a cul-de-sac in the Northeast|in an older suburb with a train station, in the Northeast|in the suburbs near the Northeast coast|in a split-level suburb in the Northeast|in a leafy suburb of an old Northeastern city|in a beach suburb in the Northeast|off the turnpike in the Northeast|in a suburb of a college town in the Northeast",
    ("Northeast", "rural"): "in a small New England town|down a gravel road in the rural Northeast|in dairy country in the Northeast|in the woods in northern New England",
    ("Midwest", "urban"): "in a brick two-flat neighborhood in a big Midwestern city|in a river city in the Midwest|in a Great Lakes city|near the university in a Midwestern college city|in an old factory city in the Midwest|on the south side of a big Midwestern city|in a state-capital city in the Midwest",
    ("Midwest", "suburban"): "in a suburb of a Midwestern city|in a subdivision that used to be cornfields, in the Midwest|in a ring suburb in the Midwest|in a mid-sized town in the Midwest|on the edge of a Great Lakes city|in a brick-ranch suburb in the Midwest|in a suburb with good schools in the Midwest|by the interstate outside a Midwestern city|in a former railroad suburb in the Midwest|in a suburb across the river from a Midwestern city",
    ("Midwest", "rural"): "in a farm town in the Midwest|on a county road in the upper Midwest|in a town of nine hundred people in the Plains|near a lake in the northern Midwest",
    ("Southeast", "urban"): "in a fast-growing Southern city|in a river city in the South|in a beach city in the Southeast|in an older neighborhood of a big Southern city|close to downtown in a Southern city|in a college city in the South|in a hot, flat city in Florida|in a music city in the South",
    ("Southeast", "suburban"): "in the suburbs of a Southern city|in a new subdivision in the Carolinas|in a gated community in Florida|in a bedroom community in the South|near a military base in the Southeast|in a suburb of a Tennessee city|on a cul-de-sac outside a Southern city|in a golf-course neighborhood in the Southeast|in an older suburb of a Southern city|in a lake community in the Southeast|on the Gulf side of Florida",
    ("Southeast", "rural"): "in the Appalachian foothills|in a small town in the Deep South|on a two-lane road in the rural South|in pine country in the South|in a crossroads town in the Southeast",
    ("Southwest", "urban"): "in a big Texas city|in a desert city in the Southwest|on the south side of a Texas city|in an old neighborhood of a Southwestern city|in a high-desert city in the Southwest|near downtown in a Texas city|in a border city in Texas",
    ("Southwest", "suburban"): "in the suburbs of a Texas city|in a stucco subdivision in the Southwest|in a retirement-heavy suburb in the desert|in a commuter town in the Southwest|on the edge of a city in Oklahoma|in a master-planned suburb in Texas|in a suburb of a desert city|off the loop road of a Texas city|in an older suburb in the Southwest|in a new neighborhood on the edge of the desert",
    ("Southwest", "rural"): "in ranch country in Texas|in a small town in the high desert|in an oil town in the Southwest|out past the city limits in the Southwest",
    ("West", "urban"): "in a big city on the West Coast|in a hilly neighborhood in a Western city|in a rainy city in the Northwest|near the light rail in a Western city|in an inland city in California|in a harbor city on the West Coast|in a mountain city in the West",
    ("West", "suburban"): "in a California suburb|in the suburbs of a Mountain West city|in a commuter town in the Northwest|in a planned community in the West|in a ranch-house suburb in the West|in a beach suburb in Southern California|in a suburb of a Northwestern city|in the foothill suburbs of a Mountain West city|in a tract-house suburb in California|in a cul-de-sac neighborhood in the West",
    ("West", "rural"): "in a small mountain town in the West|in orchard country in the Northwest|on dry land outside a Western town|in a logging town in the Northwest|in a farm town in California's interior",
}
HOME_WORDS = {"detached": "house", "attached": "townhouse", "mobile_home": "mobile home", "small_building": "apartment", "apartment_block": "apartment", "large_building": "apartment"}
ALOFT = {"small_building": "in a small building", "apartment_block": "in a garden complex", "large_building": "in a big building"}


def job_title(person_id: str, code: str | None, schooling: int, age: int = 40) -> str | None:
    """The same person keeps the same title for the same group."""
    if code not in JOBS:
        return None
    rows = JOBS[code]
    if code == "MGR" and age < 28:
        schooling = min(schooling, 1)
    schooling = min(schooling, 2 if age < 22 else 3 if age < 25 else 4)  # nobody is a pharmacist at 21
    level = max((k for k in rows if k <= schooling), default=min(rows))
    lower = [k for k in rows if k < level]
    rng = Random(f"{person_id}|{code}")
    if lower and rng.random() < 0.15:
        level = max(lower)
    return rng.choice(rows[level].split("|"))


# --- sentences -------------------------------------------------------------------------------------------------------
# {X} subject (name or pronoun), {s} {S} she, {o} her, {p} {P} her (possessive), {N} name. Verbs of {X} and {s}: "work[s]", "[is|are]".

def _lines(text: str) -> list[str]:
    return [line.strip() for line in text.strip().splitlines() if line.strip()]


TRAIT_LINES: dict[tuple[str, int], list[str]] = {
    ("return_habit", 1): _lines("""{X} keep[s] the packing tape by the door, because about one box in four goes back
        If something is not right, {s} send[s] it back the same evening and [doesn't|don't] feel bad about it
        {X} order[s] with one eye on the return label
        Half-liking something is reason enough for {o} to return it"""),
    ("return_habit", 0): _lines("""{X} [has|have] a closet of bad buys that {s} never got around to sending back
        Returning things feels like more trouble than it is worth, so mistakes go to a neighbor or the thrift store
        {X} would rather live with the wrong color than stand in line at the parcel counter
        {X} almost never return[s] anything, even when {s} should"""),
    ("impulsive", 1): _lines("""{X} buy[s] things at midnight and [is|are] surprised by the box three days later
        A countdown timer on a sale page works on {o} every time
        The cart rarely sits for more than five minutes
        {X} see[s] something, want[s] it, and it is on its way before {s} [has|have] thought about where it would go"""),
    ("impulsive", 0): _lines("""{X} leave[s] things in the cart for a week to see if {s} still want[s] them
        Nothing gets ordered without a list
        {X} [has|have] never bought anything because an email told {o} to
        {X} measure[s] twice, read[s] the reviews, and then wait[s] until payday anyway"""),
    ("thrift", 1): _lines("""{X} know[s] what paper towels cost at four different stores
        {X} wait[s] for the sale, stack[s] the coupon, and remember[s] the old price
        Paying full price bothers {o}, whatever is in the bank
        {X} sort[s] every search by price, lowest first"""),
    ("thrift", 0): _lines("""{X} [doesn't|don't] look at prices much
        Hunting for a coupon code strikes {o} as a waste of an evening
        {X} pay[s] what it costs and get[s] on with the day
        Sales come and go without {o} noticing"""),
    ("status", 1): _lines("""{X} notice[s] labels, {p} own and everybody else's
        {X} would rather have one expensive thing than three decent ones
        Nice things matter to {o}, and {s} [doesn't|don't] apologize for it"""),
    ("status", 0): _lines("""Store brand is fine with {o}
        {X} cut[s] the logos off when {s} can
        {X} could not name a designer if you asked"""),
    ("brand_loyal", 1): _lines("""Once a brand has worked for {o}, {s} buy[s] it until they stop making it
        {X} [has|have] worn the same make of shoes for ten years
        {X} [doesn't|don't] shop around; {s} reorder[s]"""),
    ("brand_loyal", 0): _lines("""{X} [has|have] no loyalty to any brand and could not say who made the last thing {s} bought
        {X} never buy[s] the same make twice if there is something newer or cheaper"""),
    ("novelty", 1): _lines("""{X} like[s] trying things nobody {s} know[s] has tried yet
        Every few months there is a new gadget on the counter
        {X} get[s] bored easily, and it shows in what turns up at the door"""),
    ("novelty", 0): _lines("""{X} [has|have] bought the same handful of things for years
        New versions of things that worked fine annoy {o}
        {X} [is|are] not one for experiments"""),
    ("indecisive", 1): _lines("""{X} can go back and forth between two blues for a week and then order both
        {X} ask[s] three people before ordering a lamp
        Choosing is the hard part, so {s} often order[s] a pair and compare[s]"""),
    ("indecisive", 0): _lines("""{X} decide[s] in a minute and [doesn't|don't] look back
        Choosing has never been a problem for {o}"""),
    ("bulk", 1): _lines("""{X} buy[s] in bulk and [has|have] shelves of it to prove it
        If {s} [is|are] paying for a delivery, the box had better be full
        There is always a spare one of everything somewhere"""),
    ("bulk", 0): _lines("""{X} buy[s] one of a thing, when the last one is gone
        Orders are small, usually a single item"""),
    ("burst", 1): _lines("""{X} [doesn't|don't] order anything for two months and then five things in a weekend
        Orders come in waves, usually when something in the house gets on {p} nerves"""),
    ("burst", 0): _lines("""{X} order[s] at a steady pace, like paying a bill"""),
    ("patience", 1): _lines("""It takes a lot to make {o} raise {p} voice at a stranger
        {X} [is|are] patient on the phone, partly because {s} [has|have] been on the other end of one"""),
    ("patience", 0): _lines("""{X} [has|have] no patience for being put on hold
        A late package ruins {p} mood out of all proportion
        {X} write[s] short, sharp messages when something goes wrong, and sometimes regret[s] them"""),
    ("openness", 1): _lines("""{X} will tell a stranger on the phone the whole story, starting with the weather
        Ask {o} one question and you get the family history"""),
    ("openness", 0): _lines("""{X} [doesn't|don't] volunteer much; you have to ask
        {X} keep[s] private things private, also with customer service"""),
    ("gift_giver", 1): _lines("""{X} start[s] on Christmas presents in September
        {X} remember[s] every birthday in the family and a good many outside it
        A fair share of what {s} order[s] is for somebody else"""),
    ("gift_giver", 0): _lines("""Presents are gift cards, if {s} remember[s] at all
        {X} [is|are] bad at presents and know[s] it"""),
}
LIKES: dict[str, list[str]] = {
    "cooking": _lines("""{X} cook[s] most nights and [has|have] opinions about knives
        Sundays are for a pot of something that takes four hours"""),
    "baking": _lines("""{X} bake[s] for every office party and school sale going
        The bread started as a phase and never stopped"""),
    "coffee": _lines("""Mornings start with a hand grinder and no talking
        {X} [is|are] particular about coffee and not much else"""),
    "tea": _lines("""There is a whole shelf of tea in the kitchen"""),
    "barbecue": _lines("""{X} get[s] up at five to start a brisket
        The grill gets more care than the car"""),
    "snacks": _lines("""{X} keep[s] a drawer of snacks that nobody else is supposed to know about"""),
    "gardening": _lines("""The tomatoes are a point of pride
        {X} start[s] seeds on the windowsill in February
        From April on, evenings are for weeding"""),
    "diy": _lines("""{X} [has|have] fixed most things in the place at least once, some of them twice
        There is always one unfinished project and a borrowed saw"""),
    "home_decor": _lines("""{X} rearrange[s] the living room about twice a year
        Picking paint colors is {p} idea of a good Saturday"""),
    "audio": _lines("""{X} own[s] more records than shelves
        {X} can hear the difference between speakers and will explain it"""),
    "gaming": _lines("""{X} play[s] online with the same four people most Thursday nights
        A lot of evenings go to games"""),
    "computing": _lines("""{X} built {p} own computer and [is|are] never quite done with it"""),
    "phone": _lines("""{X} [is|are] rarely more than an arm's length from {p} phone"""),
    "smart_home": _lines("""The lights, the thermostat and the doorbell all talk to each other, most days"""),
    "photography": _lines("""{X} take[s] pictures of birds, bridges and other people's weddings"""),
    "tv": _lines("""The TV is on from dinner until bed
        {X} will watch anything with a detective in it"""),
    "running": _lines("""{X} run[s] four mornings a week and log[s] every mile
        {X} sign[s] up for a half marathon each spring and complain[s] about it until the start"""),
    "cycling": _lines("""{X} ride[s] on weekends and keep[s] the bike in better shape than {o}self"""),
    "yoga": _lines("""{X} roll[s] out a mat before anybody else is up"""),
    "strength": _lines("""{X} lift[s] three times a week, in the garage when it is not too cold"""),
    "hiking": _lines("""{X} [is|are] on a trail most Sundays, rain or not
        The hiking boots are the most expensive shoes {s} own[s]"""),
    "swimming": _lines("""{X} swim[s] laps at the Y before work hours"""),
    "team_sports": _lines("""{X} play[s] in a rec league that takes itself too seriously"""),
    "fishing": _lines("""{X} fish[es] whenever the weather and the calendar allow it
        The truck smells of bait from May to October"""),
    "golf": _lines("""{X} golf[s] badly and often"""),
    "skincare": _lines("""The bathroom shelf is a small laboratory of serums"""),
    "makeup": _lines("""{X} [does|do] friends' makeup before weddings"""),
    "fiction": _lines("""{X} go[es] through two novels a week, mostly mysteries
        There is a stack of library books by the bed"""),
    "nonfiction": _lines("""{X} read[s] history, the thicker the better"""),
    "crafts": _lines("""{X} knit[s] through every meeting that allows it
        The spare corner belongs to the sewing machine"""),
    "painting": _lines("""{X} paint[s] small watercolors and give[s] most of them away"""),
    "music_making": _lines("""{X} play[s] guitar, well enough for the family and not for strangers"""),
    "board_games": _lines("""Friday is board game night, and the rules are the rules"""),
    "puzzles": _lines("""There is usually a thousand-piece puzzle on the table"""),
    "travel": _lines("""{X} live[s] for the next trip and plan[s] it in a spreadsheet"""),
    "car": _lines("""{X} [does|do] {p} own oil changes and talk[s] to the car while at it"""),
    "vitamins": _lines("""{X} line[s] up {p} vitamins on the counter every Sunday night"""),
    "religious_festive": _lines("""Church fills most of Sunday and a couple of evenings a week"""),
    "party": _lines("""{X} [is|are] the one who hosts, decorates and overbuys paper plates"""),
}
TROUBLES: dict[str, tuple[list[str], str]] = {  # what holds now, and a clause for what no longer does ("" if it cannot stop)
    "wide_feet": (["{P} feet are wide, and regular shoes pinch by noon", "{X} need[s] a wide shoe and half the time ends up with one that isn't"], ""),
    "narrow_feet": (["{P} heels slip out of most shoes, because {p} feet are so narrow"], ""),
    "tall": (["{X} [is|are] tall enough that sleeves stop short of the wrist"], ""),
    "petite": (["{X} [is|are] short, and pants off the rack drag on the floor"], ""),
    "between_sizes": (["{X} fall[s] between two sizes, one on top and another below"], "used to fall between two sizes until {p} weight changed"),
    "small_hands": (["{P} hands are small, and most tools and controllers are made for somebody else"], ""),
    "big_head": (["No one-size hat has ever fit {o}"], ""),
    "fragrance_sensitive": (["Scented candles and detergents give {o} a headache", "Perfume in a product sets off {p} asthma"], ""),
    "wool_itch": (["Wool makes {o} itch, even the expensive kind"], ""),
    "nickel_allergy": (["Cheap metal gives {o} a rash, so watches and earrings are a gamble"], ""),
    "latex_allergy": (["{X} [is|are] allergic to latex"], ""),
    "sleeps_hot": (["{X} sleep[s] hot and kick[s] off anything heavier than a sheet"], "used to overheat at night"),
    "noise_sensitive": (["Loud appliances get to {o} within a minute"], ""),
    "gluten_free": (["Nothing with gluten comes into the kitchen"], ""),
    "no_caffeine": (["{P} doctor took {o} off caffeine"], "was off caffeine until the doctor cleared it"),
    "low_sugar": (["There is diabetes in the house, so sweets mostly stay out of it"], ""),
    "vegan": (["{X} [doesn't|don't] eat, wear or sleep on anything from an animal"], ""),
    "induction_hob": (["The stove is induction, and half the old pans are useless on it"], "had an induction stove in a former kitchen"),
    "narrow_stairs": (["The stairs are narrow, with a turn that has defeated more than one couch"], "used to live up a narrow flight of stairs"),
    "small_apartment": (["There is not much room at home, and everything has to earn its place"], "used to live in a place with hardly any room"),
    "tiny_counter": (["The kitchen has about two feet of counter"], "used to cook on two feet of counter"),
    "no_drilling": (["The lease says no holes in the walls"], "used to rent under a lease that forbade holes in the walls"),
    "no_outdoor_space": (["There is no yard and no balcony"], "used to live without a yard or a balcony"),
    "old_wiring": (["The wiring is old, and the breaker trips if two things heat up at once"], "used to live with wiring that tripped at every kettle"),
    "weak_wifi": (["The Wi-Fi is poor and only does 2.4 GHz"], "had poor Wi-Fi before changing the provider"),
    "iphone_home": (["Everybody around {o} is on an iPhone"], "was all iPhone until a switch to Android"),
    "android_home": (["{X} [has|have] only ever had Android around the house"], "was all Android until a switch to an iPhone"),
    "old_tv": (["The TV is old and has none of the newer sockets"], "had an ancient TV until the new one came"),
    "no_apps": (["{X} refuse[s] to buy anything that wants an app or an account"], ""),
    "mouthing_toddler": (["Everything within reach of the little one goes into the mouth"], "had a child who put everything in the mouth"),
    "sleeping_baby": (["The baby wakes at every sound"], "had a baby who woke at every sound"),
    "heavy_chewer": (["{dog} destroys toys and beds in an afternoon"], "had a dog that chewed through everything"),
    "big_dog": (["{bigdog} is too big for what stores call large"], "had a dog too big for what stores call large"),
    "picky_cat": (["{cat} refuses any food that is new"], "had a cat that refused anything new"),
    "helps_parent": (["{X} shop[s] for {p} {parent} too, whose hands are stiff with arthritis"], "used to shop for {p} {parent}, whose hands were stiff with arthritis"),
    "low_vision": (["Small print has become a problem for {p} eyes"], "had trouble with small print until the eye operation"),
    "back_injury": (["{P} back rules out lifting anything heavy"], "could not lift for a while because of {p} back"),
    "wrist_injury": (["{P} wrist is in a splint for now"], "had one hand in a splint for a while"),
    "hates_assembly": (["{X} will pay extra not to meet another hex key"], ""),
    "hates_synthetics": (["{X} can tell polyester by touch and won't wear it"], ""),
    "no_plastic_food": (["{X} keep[s] plastic away from food; it is all glass jars and steel"], ""),
    "partner_vetoes": (["Anything big for the house has to get past {partner} first"], "had a partner who vetoed the expensive surprises"),
    "orders_to_compare": (["{X} order[s] a few versions, keep[s] one and send[s] back the rest"], ""),
    "one_event": (["{X} [has|have] been known to wear a dressy thing once and return it"], ""),
}
MONTHS = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]


class Teller:
    """Writes one backstory. Every method states facts of the person or returns nothing."""

    TODAY = date(2026, 12, 31)

    def __init__(self, person: Person, rng: Random) -> None:
        self.p, self.rng, self.d = person, rng, person.demography
        self.they = person.gender == "nonbinary"
        self.words = {"woman": ("she", "her", "her"), "man": ("he", "him", "his")}.get(person.gender, ("they", "them", "their"))
        self.age = _age(person.born, self.TODAY)
        self.home = [m for m in person.household if m["from"] <= self.TODAY and m["until"] is None]
        self.partner = next((m for m in self.home if m["relation"] == "partner"), None)
        self.children = sorted((m for m in self.home if m["relation"] == "child"), key=lambda m: m["born"])
        self.pets = [x for x in person.pets if x["until"] is None and x["name"]]
        self.work = person.states["work"][-1]
        self.married = person.states["partnership"][-1] == "married"
        self.place = rng.choice(WHERE[self.d["region"], self.d["setting"]].split("|"))

    # wording

    def say(self, text: str, **more: str) -> str:
        """Fills a line and ends it."""
        he, him, his = self.words
        name = not self.they and self.rng.random() < 0.18
        text = re.sub(r"\[([^\]|]*)\|([^\]|]*)\]", lambda m: m[2] if self.they else m[1], text)
        text = re.sub(r"\[(e?s)\]", "" if self.they else r"\1", text)
        text = text.replace("{o}self", {"her": "herself", "him": "himself"}.get(him, "themself"))
        text = text.format(X=self.p.name if name else he, N=self.p.name, s=he, S=he.capitalize(), o=him, p=his, P=his.capitalize(), **more)
        return text[0].upper() + text[1:] + ("" if text[-1] in ".!?" else ".")

    def when(self, day: date) -> str:
        year, rng = day.year, self.rng
        season = "winter" if day.month in (1, 2) else "spring" if day.month < 6 else "summer" if day.month < 9 else "fall" if day.month < 12 else "end"
        if season == "end":
            return rng.choice((f"in December {year}", f"at the end of {year}", f"in {year}"))
        return rng.choice((f"in {MONTHS[day.month - 1]} {year}", f"in the {season} of {year}", f"in {year}", f"in {'early ' if day.month < 5 else 'late ' if day.month > 8 else 'mid-'}{year}"))

    def spouse(self, m: Mapping[str, Any], married: bool) -> str:
        return ({"woman": "wife", "man": "husband"}[m["sex"]] if married else self.rng.choice(({"woman": "girlfriend", "man": "boyfriend"}[m["sex"]], "partner"))) + " " + m["name"]

    def title(self, code: str | None) -> str | None:
        return job_title(self.p.person_id, code, {"no high school diploma": 0, "high school": 1, "some college": 2, "bachelor's degree": 3, "graduate degree": 4}[self.d["education"]], self.age)

    def roof(self) -> str:
        kind, beds = self.d["home_type"], self.d["bedrooms"]
        word = HOME_WORDS[kind]
        if beds == 0 and word == "apartment":
            return "a studio"
        size = {1: "one-bedroom ", 2: "two-bedroom ", 3: "three-bedroom ", 4: "four-bedroom ", 5: "five-bedroom "}.get(beds, "") if self.rng.random() < 0.6 else ""
        old = "old " if self.d["built"] <= 1940 and self.rng.random() < 0.6 else "new " if self.d["built"] >= 2020 and self.rng.random() < 0.6 and not size else ""
        text = _a(f"{old}{size}{word}")
        return text + (f" {ALOFT[kind]}" if kind in ALOFT and self.rng.random() < 0.35 else "")

    # sentences

    def opener(self) -> str:
        rng, place, title = self.rng, self.place, self.title(self.d["occupation"])
        age = str(self.age)
        if self.work == "student":
            study = "in graduate school" if self.d["education"] in ("bachelor's degree", "graduate degree") else "still in high school" if self.d["education"] in ("no high school diploma",) and self.age < 20 else "in college"
            options = [f"{{N}} is {age} and {study}, {place}", f"At {age}, {{N}} is {study} and lives {place}"]
        elif self.work in ("full_time", "part_time") and title:
            part, a = ("part-time ", _a("part-time " + title)) if self.work == "part_time" else ("", _a(title))
            options = [f"{{N}}, {age}, works {part}as {_a(title)} {place}", f"{{N}} is {age} and lives {place}, where {{s}} work[s] {part}as {_a(title)}",
                       f"At {age}, {{N}} is {a} {place}", f"{{N}} is {_a(age + '-year-old ' + part + title)} {place}",
                       f"{{N}} lives {place}, is {age}, and works {part}as {_a(title)}", f"{{N}} works {part}as {_a(title)} {place} and is {age}",
                       f"{self.place[0].upper() + self.place[1:]}, {{N}}, {age}, earns a living as {a}"]
        elif self.work in ("full_time", "part_time"):
            options = [f"{{N}} is {age}, works{' part-time' if self.work == 'part_time' else ''}, and lives {place}"]
        elif self.work == "retired":
            was = title if title and self.p.person_id[-1] not in "01" else None
            options = [f"{{N}}, {age}, is a retired {was} {place}", f"{{N}} is {age}, worked as {_a(was)} and is now retired {place}"] if was else [
                f"{{N}} is {age} and retired, {place}", f"{{N}}, {age}, lives {place} and has been out of the workforce for years"]
            if not was and any(e.event == "retired" for e in self.p.life):
                options = options[:1]
        elif self.work == "unemployed":
            options = [f"{{N}}, {age}, is looking for work {place}", f"{{N}} is {age}, lives {place}, and is between jobs" + (f"; the last one was as {_a(title)}" if title else "")]
        elif self.work == "disabled":
            options = [f"{{N}} is {age}, lives {place}, and can no longer work because of {{p}} health", f"{{N}}, {age}, is on disability and lives {place}"]
        else:
            small = any(_age(c["born"], self.TODAY) < 13 for c in self.children)
            options = [f"{{N}} is {age} and lives {place}; {{s}} [is|are] " + ("at home with the kids" if small and len(self.children) > 1 else "at home with the little one" if small and _age(self.children[-1]["born"], self.TODAY) < 6
                       else "not working at the moment"), f"{{N}}, {age}, runs the household {place} and has no paid job"]
        return self.say(rng.choice(options))

    def household(self) -> str:
        """Who else is there, and in what kind of home."""
        rng, d, roof = self.rng, self.d, self.roof()
        others = [m for m in self.home if m["relation"] not in ("partner", "child")]
        mates = [m for m in others if m["relation"] == "housemate"]
        parents = [m for m in others if m["relation"] == "parent"]
        kids = [c for c in self.children if _age(c["born"], self.TODAY) < 18]
        verb = {"owning": rng.choice(("own[s]", "own[s]", "[has|have]")), "renting": "rent[s]", "sharing": "share[s]", "with_family": "live[s] in"}[d["place"]]
        company = self.company(others)
        if not company:
            return self.say(rng.choice((f"{{X}} live[s] alone in {roof}", f"{{X}} {verb} {roof} and live[s] there alone", f"{{X}} [has|have] {roof} to {{o}}self", f"It is just {{o}}, in {roof}")))
        together = _and(company)
        options = [f"{{X}} live[s] with {together} in {roof}", f"{{X}} share[s] {roof} with {together}"]
        if self.partner:
            spouse, name = self.spouse(self.partner, self.married), self.partner["name"]
            their = {"owning": "own", "renting": "rent"}.get(d["place"], "live in")
            if not others and not self.children:
                options = [f"{{S}} and {{p}} {spouse} {their} {roof}", f"{{X}} live[s] with {{p}} {spouse} in {roof}", f"It is just {{o}} and {{p}} {spouse}, in {roof}"]
            elif not others and kids and len(kids) == len(self.children) <= 4:
                named = self.listed(kids)
                options = [f"{{S}} and {{p}} {spouse} are raising {named} in {roof}", f"{{X}} [has|have] {_number(len(kids))} {'kid' if len(kids) == 1 else 'kids'} with {{p}} {spouse}: {named}; they {their} {roof}",
                           f"There are {_number(len(kids) + 2)} of them in {roof}: {{o}}, {{p}} {spouse}, and {named}"]
                if min(c["born"] for c in kids) < self.partner["from"]:
                    del options[1]  # not a child of both
            elif len(company) > 2:
                options.append(f"It is a full house: besides {name}, who is {{p}} {spouse.split(' ')[0]}, there {'is' if len(company) == 2 else 'are'} {_and(company[1:])}")
        elif kids and not others and len(kids) == len(self.children) <= 4:
            named = self.listed(kids)
            options = [f"{{X}} [is|are] raising {named} on {{p}} own in {roof}", f"{{X}} live[s] in {roof} with {named}", f"It is {{o}} and {'' if len(kids) == 1 else '{p} kids '}{named} in {roof}"]
        elif parents and len(parents) == len(others) and not self.children:
            both = "parents" if len(parents) == 2 else {"woman": "mother", "man": "father"}[parents[0]["sex"]]
            theirs = "parents'" if both == "parents" else both + "'s"
            options = [f"{{X}} live[s] with {{p}} {both} in {roof}", f"{{X}} [has|have] a room at {{p}} {theirs} place, {roof}", f"Home is {{p}} {theirs} place, {roof}"]
            if self.age < 32:
                options.append(f"{{X}} still live[s] with {{p}} {both}, in {roof}")
        elif mates and len(mates) == len(others) and not self.children:
            who = f"a roommate named {mates[0]['name']}" if len(mates) == 1 else f"{_number(len(mates))} roommates"
            options = [f"{{X}} share[s] {roof} with {who}", f"{{X}} split[s] the {'mortgage' if d['place'] == 'owning' else 'rent'} on {roof} with {who}"]
        return self.say(rng.choice(options))

    def company(self, others: list[Mapping[str, Any]]) -> list[str]:
        out = []
        if self.partner:
            out.append("{p} " + self.spouse(self.partner, self.married))
        if self.children:
            out.append(self.brood(self.children))
        parents = [m for m in others if m["relation"] == "parent"]
        if parents:
            out.append("{p} parents" if len(parents) == 2 else "{p} " + {"woman": "mother", "man": "father"}[parents[0]["sex"]])
        words = {"sibling": ("sister", "brother", "siblings"), "grandchild": ("granddaughter", "grandson", "grandchildren"), "grandparent": ("grandmother", "grandfather", "grandparents"),
                 "housemate": ("roommate", "roommate", "roommates"), "relative": ("relative", "relative", "relatives")}
        for relation, (woman, man, many) in words.items():
            group = [m for m in others if m["relation"] == relation]
            if len(group) == 1 and relation == "relative":
                out.append(f"a relative named {group[0]['name']}")
            elif len(group) == 1:
                out.append(("a " if relation == "housemate" else "{p} ") + (woman if group[0]["sex"] == "woman" else man) + (" named " if relation == "housemate" else " ") + group[0]["name"])
            elif group:
                out.append((f"{_number(len(group))} " if relation in ("housemate", "relative") else "{p} " + _number(len(group)) + " ") + many)
        return out

    def listed(self, kids: list[Mapping[str, Any]]) -> str:
        """Names with ages; the ages of babies as when they were born."""
        ages = [_age(c["born"], self.TODAY) for c in kids]
        if len(kids) == 1:
            word = {"woman": "daughter", "man": "son"}[kids[0]["sex"]]
            return "{p} " + (f"{ages[0]}-year-old" if ages[0] else "baby") + f" {word} {kids[0]['name']}"
        return _and([f"{c['name']} ({a or 'a baby'})" for c, a in zip(kids, ages)])

    def brood(self, children: list[Mapping[str, Any]]) -> str:
        ages = [_age(c["born"], self.TODAY) for c in children]
        if all(a >= 18 for a in ages):
            return ("{p} grown " + {"woman": "daughter", "man": "son"}[children[0]["sex"]] + " " + children[0]["name"]) if len(children) == 1 else f"{_number(len(children))} grown children ({_and([c['name'] for c in children])})"
        if len(children) == 1:
            c, age = children[0], ages[0]
            how_old = f"{age}" if age else f"born {self.when(c['born'])}"
            return "{p} " + {"woman": "daughter", "man": "son"}[c["sex"]] + f" {c['name']}, {how_old}" + ","
        if len(children) <= 3 and self.rng.random() < 0.7:
            return "{p} kids " + _and([f"{c['name']} ({a if a else 'a baby'})" for c, a in zip(children, ages)])
        return f"{_number(len(children))} children" + (f" between {min(ages)} and {max(ages)}" if min(ages) and max(ages) > min(ages) else "")

    def events(self) -> list[tuple[float, str]]:
        """What happened since 2021, with a weight for how much it matters."""
        out: list[tuple[float, str]] = []
        p, rng, seen = self.p, self.rng, set()
        final = p.states["partnership"][-1]
        babies = {c["name"] for c in self.children if _age(c["born"], self.TODAY) == 0}
        for e in reversed(p.life):
            if e.event in seen or e.when > self.TODAY:
                continue
            w, note = self.when(e.when), e.note
            options: list[str] = []
            weight = 1.0
            match e.event:
                case "divorced":
                    weight, options = 3.0, [f"The divorce from {note} came through {w}", f"{{X}} and {note} divorced {w}", f"{{P}} marriage to {note} ended {w}"]
                case "separated":
                    weight, options = 1.6, [f"{{X}} and {note} split up {w}", f"{{X}} lived with {note} until {w[3:]}" if w.startswith("in ") else f"{{X}} and {note} split up {w}"]
                case "widowed":
                    spouse = next((m for m in p.household if m["name"] == note), None)
                    word = {"woman": "wife", "man": "husband"}[spouse["sex"]] if spouse else "spouse"
                    weight, options = 4.0, [f"{{P}} {word} {note} died {w}", f"{{X}} lost {{p}} {word} {note} {w} and [is|are] still getting used to the quiet"]
                case "married" if final == "married":
                    weight, options = 2.2, [f"{{X}} and {note} got married {w}", f"{{X}} married {note} {w}", f"The wedding, {w}, was {_a(rng.choice(('small', 'big', 'courthouse', 'backyard')))} one"]
                case "moved_in_together" if self.partner and self.partner["name"] == note and final == "partnered":
                    weight, options = 1.8, [f"{{X}} and {note} moved in together {w}", f"{{X}} [has|have] lived with {note} since {w[3:]}" if w.startswith("in ") else f"{{X}} and {note} moved in together {w}"]
                case "birth" if any(c["name"] == note for c in self.children) and note not in babies:
                    weight, options = 2.5, [f"{note} was born {w}", f"{note} arrived {w} and rearranged everything"]
                case "bought_home":
                    first = note == "first home"
                    weight = 2.5
                    options = [f"{{X}} bought {{p}} {'first ' if first else ''}home {w}", f"{'After years of renting, ' if first and p.states['home'][0] == 'renting' else ''}{{s}} bought a place {w}"]
                case "moved_home" if "bought_home" not in seen and self.d["place"] != "with_family":
                    far = {"near": "across town", "same_state": "to another part of the state", "same_region": "from the next state over", "other_region": "from the other side of the country"}[note]
                    weight = 2.0 if note == "other_region" else 1.0
                    options = [f"{{X}} moved {far} {w}" if note in ("near", "same_state") else f"{{X}} moved here {far} {w}"]
                case "job_loss":
                    after = next((x.when for x in p.life if x.event == "new_job" and x.when > e.when), None)
                    again, slow = after is not None, after is None or (after - e.when).days > 150
                    how = " and took a while to find the next one" if again and slow else " and had another within weeks" if again and (after - e.when).days < 60 else " and found another a few months later" if again else " and [is|are] still looking" if self.work == "unemployed" else ""
                    weight, options = 2.0, [f"{{X}} lost {{p}} job {w}{how}", f"A layoff {w} " + ("cost {o} a few hard months" if again and slow else "changed the budget at home")]
                case "new_job" if self.work in ("full_time", "part_time"):
                    title = self.title(note)
                    if title and note == self.d["occupation"]:
                        options = [f"{{X}} started the current job {w}", f"The present job dates from {w[3:] if w.startswith('in ') else str(e.when.year)}"]
                case "retired" if self.work == "retired":
                    title = self.title(note)
                    weight, options = 2.4, [f"{{X}} retired {w}", f"{{X}} stopped working {w}" + (f" after a long time as {_a(title)}" if title and self.age > 58 else ""), f"Retirement came {w}, and the days still feel long"]
                case "graduated" if note != "high school":
                    weight, options = 1.8, [f"{{X}} finished {{p}} {note} {w}", f"{{X}} graduated {w} with {_a(note)}"]
                case "graduated":
                    weight, options = 1.2, [f"{{X}} finished high school {w}"]
                case "child_left_home":
                    weight, options = 1.3, [f"{{P}} {self.child_word(note)} {note} moved out {w}", f"{{P}} {self.child_word(note)} {note} left home {w}"]
                case "child_returned" if any(c["name"] == note for c in self.children):
                    weight, options = 1.8, [f"{note} moved back home {w}", f"{{P}} {self.child_word(note)} {note} is back in {{p}} old room since {w[3:]}" if w.startswith("in ") else f"{note} came back home {w}"]
                case "grandchild":
                    weight, options = 1.6, [f"{{X}} became a grandparent again {w}, to {note}" if sum(m["relation"] == "grandchild" for m in self.d["family"]) > 1 else f"{{P}} first grandchild, {note}, was born {w}"]
                case "bereavement" if note in ("mother", "father"):
                    weight, options = 2.2, [f"{{P}} {note} died {w}", f"{{X}} lost {{p}} {note} {w}"]
                case "became_carer":
                    if any(m["relation"] == "parent" and {"woman": "mother", "man": "father"}[m["sex"]] == note for m in (*self.d["family"], *self.home)):
                        weight, options = 2.4, [f"{{X}} [has|have] been looking after {{p}} {note} since {e.when.year}", f"Since {e.when.year} {{s}} [has|have] been driving {{p}} {note} to appointments and doing the shopping"]
                case "illness":
                    weight, options = 1.4, [f"{note[0].upper() + note[1:]} put {{o}} in the hospital {w}", f"{{X}} [was|were] in the hospital {w} with {note}" if note not in ("an operation", "gallbladder surgery", "a hernia operation", "cancer treatment") else f"{{X}} went through {note} {w}"]
                case "injury":
                    weight, options = 1.2, [f"{{X}} hurt {{p}} {note} {w}", f"A bad {note} kept {{o}} off {{p}} feet for a while {w}" if note in ("back", "knee", "ankle") else f"{{X}} hurt {{p}} {note} {w}"]
                case "limitation" if not any(x.event == "recovered" and x.when > e.when and x.note == note for x in p.life):
                    weight = 1.6
                    options = {"walking": [f"Walking has been hard since {e.when.year}"], "hands": [f"{{P}} hands have been stiff since {e.when.year}"], "hearing": [f"{{P}} hearing has been going since {e.when.year}"],
                               "energy": [f"{{X}} [has|have] tired easily since {e.when.year}"], "sight": [f"{{P}} eyesight has been failing since {e.when.year}"]}[note]
                case "new_pet" if any(f"{x['kind']} {x['name']}" == note for x in self.pets):
                    kind, name = note.split(" ", 1)
                    weight, options = 1.2, [f"{name}, the {kind}, came {w}"]
                case "pet_died":
                    kind, name = note.split(" ", 1)
                    weight, options = 1.0, [f"The {kind}, {name}, died {w}", f"{{X}} still miss[es] {name}, the {kind} that died {w}"]
                case "new_hobby" if note in p.interests[-1][1]:
                    weight, options = 1.3, [f"{{X}} took up {HOBBIES[note]} {w}", f"{{X}} got into {HOBBIES[note]} {w}"]
                case "expecting" if any(m["relation"] == "child" and m["born"] > self.TODAY and m["until"] is None for m in p.household):
                    weight, options = 5.0, [f"A baby is {note.replace('due ', 'due in ')}"]
                case "started_school" if self.work == "student":
                    weight, options = 1.5, [f"{{X}} started {note} {w}"]
                case "stopped_work" if self.work in ("at_home", "disabled"):
                    why = {"health": " because of {p} health", "children": " to be with the children", "carer": " to look after family"}.get(note, "")
                    weight, options = 1.8, [f"{{X}} stopped working {w}{why}"]
                case "partner_job_loss" if self.partner and self.partner["name"] == note and self.partner.get("work") == "unemployed":
                    weight, options = 1.8, [f"{note} lost {({'woman': 'her', 'man': 'his'})[self.partner['sex']]} job {w} and is still looking"]
            seen.add(e.event)
            if options:
                out.append((weight * rng.uniform(0.6, 1.4), self.say(rng.choice(options))))
        return out

    def child_word(self, name: str) -> str:
        child = next((m for m in (*self.p.household, *self.d["family"]) if m["name"] == name), None)
        return {"woman": "daughter", "man": "son"}[child["sex"]] if child else "child"

    def roots(self) -> str | None:
        d, rng, name = self.d, self.rng, {"south_asian": None, "southeast_asian": None, "african": None, "european": None, "slavic": None, "persian": None, "caribbean": None,
                                          "native": None, "filipino": "Tagalog", "haitian": "Haitian Creole", "other": None, "english": None}
        tongue = name.get(d["language"], d["language"].capitalize())
        if d["born_abroad"] and d["years_in_us"] is not None:
            years = d["years_in_us"]
            since = "came to the US only recently" if years < 5 else "came to the US as a child" if years >= self.age - 14 else f"came to the US some {years} years ago"
            tail = f" and still speak[s] {tongue} at home" if tongue and since[-1] != "y" else ""
            return self.say(f"{{X}} {since}{tail}" if not tail or rng.random() < 0.7 else f"{{X}} {since}; at home it is mostly {tongue}")
        if tongue and rng.random() < 0.5:
            return self.say(f"{tongue} is the language at home")
        grown = [m for m in d["family"] if m["relation"] == "child" and _age(m["born"], self.TODAY) >= 18]
        if len(grown) >= 1 and self.age > 45:
            where = rng.choice(("live on their own", "are grown and gone", "have places of their own"))
            if len(grown) == 1:
                word = "daughter" if grown[0]["sex"] == "woman" else "son"
                return self.say(f"{{P}} {word} {grown[0]['name']} lives on {'her' if word == 'daughter' else 'his'} own now")
            some = "{P} other children" if self.children else "{P} children"
            return self.say(f"{some}, {_and([m['name'] for m in grown])}, {where}")
        if d["education"] in ("bachelor's degree", "graduate degree") and self.age > 26 and self.work in ("at_home", "part_time") and rng.random() < 0.5:
            return self.say("{X} [has|have] a college degree that {s} [is|are] not using much right now")
        return None

    def habits(self) -> list[str]:
        """The one or two traits that stand out most, and the pace if it is unusual."""
        typical = {"return_habit": 0.3, "status": 0.32, "indecisive": 0.34}
        stand_out = sorted(self.p.traits.items(), key=lambda kv: -abs(kv[1] - typical.get(kv[0], 0.47)) + 0.12 * self.rng.random())
        out = []
        pace = self.p.orders_per_year
        if pace >= 30:
            out.append(self.say(self.rng.choice(("The delivery drivers know {o} by name", "Hardly a week goes by without a box on the step", "{X} order[s] nearly everything online, down to the dish soap"))))
        elif pace <= 2.5 and self.rng.random() < 0.6:
            out.append(self.say(self.rng.choice((
                "{X} order[s] online only when the stores nearby have let {o} down", "A box at the door is a rare event", "{X} order[s] maybe twice a year", "{X} would rather go to a store and hold the thing first",
                "{X} forget[s] the password between one order and the next", "Online shopping is a last resort for {o}"))))
        for trait, x in stand_out[:2]:
            middle = typical.get(trait, 0.47)
            if abs(x - middle) > 0.2:
                out.append(self.say(self.rng.choice(TRAIT_LINES[trait, int(x > middle)])))
        return out

    def likes(self) -> str | None:
        now = {t: w for t, w in self.p.interests[-1][1].items() if t in LIKES and w >= 0.5}
        if not now:
            return None
        tag = max(now, key=lambda t: now[t] + 0.3 * self.rng.random())
        return self.say(self.rng.choice(LIKES[tag]))

    def animals(self) -> str | None:
        if not self.pets:
            return None
        by_kind: dict[str, list[str]] = {}
        for x in self.pets:
            by_kind.setdefault(x["kind"], []).append(x["name"])
        named = [(f"a {kind} named {them[0]}" if len(them) == 1 else f"{_number(len(them))} {kind}s, {_and(them)}") for kind, them in by_kind.items()]
        if len(self.pets) == 1:
            x, kind = self.pets[0], self.pets[0]["kind"]
            size = {"small": "small ", "giant": "enormous "}.get(x["size"] or "", "")
            return self.say(self.rng.choice((f"{{X}} [has|have] a {size}{kind} named {x['name']}", f"There is also {x['name']}, a {size}{kind}", f"The {kind}, {x['name']}, runs the place", f"{x['name']} the {kind} gets the best seat")))
        listed = _and(named) if len(by_kind) == len(self.pets) else "; ".join(named)
        return self.say(self.rng.choice((f"{{X}} [has|have] {listed}", f"The animals: {listed}")))

    def trouble(self) -> str | None:
        """One circumstance, now and then two; now and then one that has ended."""
        live = [c for c in self.p.circumstances if c.until is None or c.until > self.TODAY]
        over = [c for c in self.p.circumstances if c.until is not None and c.until <= self.TODAY and TROUBLES[c.kind][1]]
        more = self.nouns()
        live = [c for c in live if all(more.get(slot) for slot in re.findall(r"\{(dog|bigdog|cat|parent|partner)\}", TROUBLES[c.kind][0][0]))]
        over = [c for c in over if "{parent}" not in TROUBLES[c.kind][1]]
        if over and (not live or self.rng.random() < 0.2):
            clause = TROUBLES[self.rng.choice(over).kind][1]
            home = clause.startswith("was all")
            return self.say(("The household " if home else "{X} ") + (clause if home or not clause.startswith("was ") else "[was|were] " + clause[4:]), **more)
        if not live:
            return None
        return self.say(self.rng.choice(TROUBLES[self.rng.choice(live).kind][0]), **more)

    def nouns(self) -> dict[str, str]:
        first = lambda kind, sizes=None: next((x["name"] for x in self.pets if x["kind"] == kind and (not sizes or x["size"] in sizes)), "")
        parents = [m for m in (*self.d["family"], *self.home) if m["relation"] == "parent" and (self.TODAY - m["born"]).days > 65 * 365.25]
        return {"dog": first("dog"), "bigdog": first("dog", ("large", "giant")), "cat": first("cat"), "partner": self.partner["name"] if self.partner else "",
                "parent": {"woman": "mother", "man": "father"}[parents[0]["sex"]] if len(parents) == 1 else ""}

    def story(self) -> str:
        rng = self.rng
        events = [text for _, text in sorted(self.events(), key=lambda x: -x[0])]
        count = rng.choices((0, 1, 2, 3), (0.4, 3, 3.6, 1.2))[0]
        chosen = events[:count]
        rng.shuffle(chosen)
        body: list[str] = [self.household()]
        rest = [x for x in (self.roots() if rng.random() < 0.7 else None, self.animals() if rng.random() < 0.45 else None, self.likes() if rng.random() < 0.75 else None) if x]
        habits = self.habits()
        tail = habits[:rng.choices((1, 2), (3, 1))[0]] + [x for x in (self.trouble() if rng.random() < 0.6 else None,) if x]
        rng.shuffle(tail)
        middle = chosen + rest
        if rng.random() < 0.5:
            rng.shuffle(middle)
        target = rng.choices((3, 4, 5, 6), (1, 3, 4, 3))[0]
        parts = [self.opener(), *body]
        names = [x["name"] for x in self.pets]  # introduced once
        for text in middle:
            if len(parts) >= target - min(1, len(tail)):
                break
            if any(n in text and any(n in done for done in parts) for n in names):
                continue  # the animal is introduced already
            parts.append(text)
        parts += tail[:max(1, target - len(parts))]
        if rng.random() < 0.12 and len(parts) > 3:
            parts[1], parts[2] = parts[2], parts[1]
        parts = parts[:6]
        for x in self.pets:  # whose animal is it, if nothing has said so
            at = next((i for i, text in enumerate(parts) if x["name"] and text.startswith(x["name"] + " ") and f"{x['name']} the " not in text), None)
            if at is not None and not any(x["name"] in text for text in parts[:at]):
                parts[at] = self.say("{P} " + x["kind"])[:-1] + " " + parts[at]
        return " ".join(re.sub(r",\.", ".", re.sub(r",, | , ", ", ", x)) for x in parts)


def _age(born: date, day: date) -> int:
    return day.year - born.year - ((day.month, day.day) < (born.month, born.day))


def _a(words: str) -> str:
    sound = words[0].lower() in "aeio" or words.startswith(("8", "18-", "80", "HVAC", "hour", "un"))
    return ("an " if sound and not words.startswith(("one", "uni", "eu")) else "a ") + words


def _number(n: int) -> str:
    return ["one", "two", "three", "four", "five", "six", "seven", "eight", "nine"][n - 1] if n < 10 else str(n)


def _and(items: list[str]) -> str:
    items = [x[:-1] if x.endswith(",") and i == len(items) - 1 else x for i, x in enumerate(items)]
    return items[0] if len(items) == 1 else ", ".join(x.rstrip(",") for x in items[:-1]) + ("," if any(x.endswith(",") for x in items[:-1]) else "") + " and " + items[-1]


def backstory(person: Person, rng: Random) -> str:
    """Three to six sentences, as things stand at the end of 2026."""
    return Teller(person, rng).story()
