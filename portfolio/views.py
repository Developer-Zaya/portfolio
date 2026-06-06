from fasthtml.common import *
from components.layout import PageLayout
from components.ui import Card

def HomeView():
    return PageLayout(
        H1("Hi, I'm Arun Jaya — Software Engineer & Builder"),
        P("My journey in tech hasn't been a straight line, and I consider that my biggest asset. I started my career as a software engineer before stepping away. Now, based out of Palatine, Illinois, I am actively rebuilding my technical foundation and leveling up my architecture skills."),
        P("I am currently pursuing my Master's degree at the University of Fairfax, diving deep into modern ecosystems like Python and FastHTML. Whether I'm designing a digital inventory system or tackling a physical home improvement project, my philosophy is exactly the same: pick the right tools for the job, architect it carefully, and build something built to last. I'm ambitious about re-entering the industry and looking forward to joining a team where I can contribute to meaningful, well-crafted products.")
    )

def WorkHistoryView():
    return PageLayout(
        H1("Work History"),
        Card(
            H3("Previous Role"),
            P("Software Engineer"),
            P("Details about the work done in the past...")
        ),
        Card(
            H3("Current Focus"),
            P("Master's degree at the University of Fairfax"),
            P("Deep dive into modern ecosystems like Python and FastHTML.")
        )
    )
