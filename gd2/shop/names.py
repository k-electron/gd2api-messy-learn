"""First names by sex, birth cohort and broad background. Written from memory of the public US lists of common baby names, in rough order of
frequency; the weights are ours. No surnames anywhere, and nobody real is meant."""

from __future__ import annotations

from random import Random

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
    "black": (("Gloria Yvonne Vanessa Denise Jacqueline Angela Sheila Regina Wanda Yolanda Valerie Stephanie Cassandra Annette Darlene Bernice Ernestine "
               "Bettye Loretta Earlene Rosa Felicia Charlene Tonya Sonya Beverly Mildred Hattie",
               "Willie Reginald Tyrone Curtis Darryl Clarence Leroy Cedric Maurice Calvin Alvin Vernon Otis Nathaniel Dwight Jerome Marvin Clifton "
               "Cornelius Roosevelt Lamont Terrence Melvin Isaac Percy Byron"),
              ("Jasmine Ebony Latoya Keisha Tamika Kiara Aaliyah Imani Destiny Tiara Raven Jada Kierra Shanice Latasha Monique Candace Tanisha "
               "Dominique Janelle Nia Precious Brianna Alexis Kenya Asia Diamond Deja Ciara Tasha Shante Zaria",
               "Darius Terrence Andre Marcus Malik Jamal Tyrone Demetrius DeAndre Jalen Isaiah Xavier Terrell Marquis Trevon Antoine Maurice Lamar "
               "Kendrick Desmond Tyree Malcolm Elijah Jermaine Devonte Corey Rashad Donte Quinton Darnell Khalil Jaylen")),
    "hispanic": (("Maria Rosa Ana Carmen Gloria Martha Teresa Guadalupe Margarita Silvia Leticia Patricia Irma Elena Juana Alicia Blanca Yolanda "
                  "Norma Esperanza Sonia Luz Rosario Josefina Norma Lourdes Mercedes Olga Raquel Graciela Socorro Dolores Consuelo Elsa",
                  "Jose Juan Luis Carlos Jesus Manuel Francisco Jorge Antonio Miguel Roberto Pedro Raul Ramon Mario Ricardo Rafael Fernando Hector "
                  "Javier Sergio Arturo Alfredo Ruben Enrique Armando Salvador Ernesto Gilberto Guillermo Julio Gerardo Rene Felipe Rodolfo"),
                 ("Maria Vanessa Gabriela Daniela Karina Alejandra Diana Stephanie Andrea Mariana Valeria Jessica Veronica Yesenia Marisol Ana "
                  "Leslie Karla Jasmine Natalia Ximena Camila Paola Fernanda Adriana Claudia Brenda Cynthia Laura Itzel Jocelyn Esmeralda Liliana "
                  "Elizabeth Monica Sandra Erika Viviana Marisela Selena Yadira Lucia Nayeli",
                  "Jose Luis Juan Carlos Jesus Miguel Jorge Alejandro Daniel Diego Victor Eduardo Angel Oscar Fernando Edgar Ivan Javier Cesar Marco "
                  "Adrian Ricardo Omar Hector Andres Mario Sergio Alexis Santiago Mateo Emilio Rafael Erick Gerardo Julio Christian Kevin David "
                  "Ruben Hugo Alan Joel Saul Israel Abraham Gustavo Cristian")),
    "south_asian": (("Sunita Anita Usha Rekha Meena Asha Nirmala Lata Shobha Kavita Geeta Sudha Rani Farida Nasreen Shanti Bharati Jaya",
                     "Rajesh Suresh Ramesh Anil Vijay Ashok Sanjay Ravi Mahesh Dinesh Mukesh Prakash Harish Arun Naveed Imran Tariq Gurpreet Mohan"),
                    ("Priya Neha Pooja Anjali Divya Shreya Swati Deepika Kavya Ayesha Sana Harpreet Nisha Aditi Riya Sneha Lakshmi Meera Fatima Ananya",
                     "Amit Rahul Rohit Vikram Arjun Karthik Nikhil Sandeep Praveen Anand Ankit Varun Kiran Siddharth Bilal Usman Manpreet Rohan Aditya "
                     "Srinivas Akash Neil")),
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
                ("Chioma Amina Blessing Hodan Tigist Adaeze Ifeoma Fatou Akosua Ruth Sagal", "Emeka Tunde Abdullahi Kofi Samuel Dawit Mamadou Chidi Ibrahim "
                 "Daniel Mohamed Femi")),
    "haitian": (("Marie Rose Mireille Yolette Ghislaine Bernadette Carline Guerda", "Jean Pierre Jacques Wilner Joseph Frantz Emmanuel Serge"),
                ("Marie Nadege Fabiola Widline Roseline Stephanie Daphne Guerline", "Jean Wilson Ricardo Stanley Jimmy Emmanuel Woodley Junior")),
    "portuguese": (("Maria Ana Fatima Rosa Lucia Teresa Helena", "Jose Joao Antonio Manuel Carlos Paulo Luis"),
                   ("Juliana Fernanda Camila Ana Patricia Bruna Larissa Aline", "Lucas Rafael Bruno Thiago Gustavo Felipe Andre Marcelo")),
    "european": (("Maria Giulia Ingrid Monique Eleni Helga Francoise Rosa Christa Ursula Elena Dorina", "Hans Giuseppe Pierre Nikos Franz Mario Klaus Luca Arben "
                  "Costas Marius"),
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
        if not taken or name not in taken:
            break
    if taken is not None:
        taken.add(name)
    return name


PETS = ("Bella Max Luna Charlie Lucy Cooper Daisy Buddy Bailey Rocky Sadie Molly Tucker Duke Bear Maggie Oliver Jack Chloe Sophie Milo Stella Zoey Penny "
        "Toby Lola Leo Ruby Gus Oreo Shadow Pepper Smokey Simba Kitty Tiger Ginger Angel Princess Cleo Mittens Biscuit Waffles Moose Hank Ollie Finn "
        "Nala Willow Peanut Boots Ziggy Louie Dexter Murphy Rusty Scout Winnie Rosie Olive Marley Ace Zeus Thor Diesel Remi Koda Hazel Otis Pickles "
        "Socks Midnight Patches Whiskers Sasha Coco Roxy Harley Loki Bandit Jasper Frankie Goose Clementine Beans Mochi Nacho Tilly").split()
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

def backstory(person, rng):
    return ""
