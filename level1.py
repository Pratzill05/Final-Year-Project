import pygame
import os
import sys

def resource_path(relative_path):
    try:
        base_path = sys._MEIPASS
    except:
        base_path = os.path.abspath(".")
    return os.path.join(base_path, relative_path)


def run_level1(screen):

    WHITE=(255,255,255)
    BLUE=(20,30,60)
    GREEN=(0,200,0)
    RED=(200,0,0)
    YELLOW=(255,255,0)

    font=pygame.font.SysFont(None,35)
    title_font=pygame.font.SysFont(None,50)

    correct_sound = pygame.mixer.Sound(resource_path("assets/sounds/correct.wav"))
    wrong_sound = pygame.mixer.Sound(resource_path("assets/sounds/wrong.wav"))

    safe_btn=pygame.Rect(150,450,200,60)
    phish_btn=pygame.Rect(450,450,200,60)

    questions=[
        {"text":"Email from bank asking password urgently","correct":"phishing"},
        {"text":"College sends official timetable PDF","correct":"safe"},
        {"text":"You won ₹5 lakh lottery click now","correct":"phishing"},
        {"text":"Teacher shares Google Drive notes","correct":"safe"},
        {"text":"Email link says verify account immediately","correct":"phishing"},
        {"text":"Official company email from @company.com","correct":"safe"}
    ]

    score=0

    for q in questions:

        answered=False
        message=""
        start_time=pygame.time.get_ticks()

        while not answered:

            time_left=10-(pygame.time.get_ticks()-start_time)//1000

            if time_left<=0:
                message="Time Up! Try Again"
                start_time=pygame.time.get_ticks()

            screen.fill(BLUE)

            score_text = font.render(f"Score: {score}", True, WHITE)
            timer=font.render(f"Time: {time_left}",True,YELLOW)

            title=title_font.render("Level 1: Phishing",True,WHITE)
            question=font.render(q["text"],True,WHITE)

            pygame.draw.rect(screen,GREEN,safe_btn)
            pygame.draw.rect(screen,RED,phish_btn)

            safe_text=font.render("Safe",True,WHITE)
            phish_text=font.render("Phishing",True,WHITE)

            feedback=font.render(message,True,YELLOW)

            screen.blit(title,(240,80))
            screen.blit(question,(120,250))
            screen.blit(score_text,(20,20))
            screen.blit(timer,(650,20))

            screen.blit(safe_text,(210,470))
            screen.blit(phish_text,(500,470))

            screen.blit(feedback,(250,550))

            for event in pygame.event.get():

                if event.type==pygame.QUIT:
                    pygame.quit()
                    exit()

                if event.type==pygame.MOUSEBUTTONDOWN:

                    if safe_btn.collidepoint(event.pos):
                        if q["correct"]=="safe":
                            correct_sound.play()
                            score+=10
                            message="Correct!"
                            pygame.time.delay(800)
                            answered=True
                        else:
                            wrong_sound.play()
                            message="Wrong! Try again"

                    if phish_btn.collidepoint(event.pos):
                        if q["correct"]=="phishing":
                            correct_sound.play()
                            score+=10
                            message="Correct!"
                            pygame.time.delay(800)
                            answered=True
                        else:
                            wrong_sound.play()
                            message="Wrong! Try again"

            pygame.display.update()

    return score