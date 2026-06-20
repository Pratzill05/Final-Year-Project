import pygame

def run_level3(screen):

    pygame.mixer.init()

    correct = pygame.mixer.Sound("assets/sounds/correct.wav")
    wrong = pygame.mixer.Sound("assets/sounds/wrong.wav")

    font = pygame.font.SysFont(None,35)

    questions = [
        {"q":"Strong password?","options":["123","password","P@ss9#"],"correct":2,"tip":"Use symbols & numbers"}
    ]

    score = 0

    for q in questions:

        answered = False
        message = ""
        start = pygame.time.get_ticks()

        while not answered:

            time_left = 10 - (pygame.time.get_ticks()-start)//1000

            if time_left <= 0:
                message = "Time Up!"
                start = pygame.time.get_ticks()

            screen.fill((20,30,60))

            btn1 = pygame.Rect(80,400,200,60)
            btn2 = pygame.Rect(300,400,200,60)
            btn3 = pygame.Rect(520,400,200,60)

            pygame.draw.rect(screen,(0,200,0),btn1)
            pygame.draw.rect(screen,(0,200,0),btn2)
            pygame.draw.rect(screen,(0,200,0),btn3)

            screen.blit(font.render(q["q"],True,(255,255,255)),(250,200))
            screen.blit(font.render(f"Time: {time_left}",True,(255,255,0)),(600,20))
            screen.blit(font.render(message,True,(255,255,0)),(200,500))

            screen.blit(font.render(q["options"][0],True,(255,255,255)),(100,420))
            screen.blit(font.render(q["options"][1],True,(255,255,255)),(320,420))
            screen.blit(font.render(q["options"][2],True,(255,255,255)),(540,420))

            for event in pygame.event.get():

                if event.type == pygame.MOUSEBUTTONDOWN:

                    if btn1.collidepoint(event.pos): choice=0
                    elif btn2.collidepoint(event.pos): choice=1
                    elif btn3.collidepoint(event.pos): choice=2
                    else: continue

                    if choice == q["correct"]:
                        correct.play()
                        score+=10
                        message="Correct!"
                        pygame.time.delay(800)
                        answered=True
                    else:
                        wrong.play()
                        message="Wrong! " + q["tip"]

            pygame.display.update()

    return score