import pygame

def run_level5(screen):

    pygame.mixer.init()

    correct = pygame.mixer.Sound("assets/sounds/correct.wav")
    wrong = pygame.mixer.Sound("assets/sounds/wrong.wav")

    font = pygame.font.SysFont(None,35)

    questions = [
        {
            "text":"Using free public WiFi without password",
            "correct":"unsafe",
            "tip":"Public WiFi can steal your data"
        },
        {
            "text":"Using VPN on public network",
            "correct":"safe",
            "tip":"VPN protects your data"
        }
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

            btn1 = pygame.Rect(150,400,200,60)
            btn2 = pygame.Rect(450,400,200,60)

            pygame.draw.rect(screen,(200,0,0),btn1)
            pygame.draw.rect(screen,(0,200,0),btn2)

            screen.blit(font.render(q["text"],True,(255,255,255)),(80,200))
            screen.blit(font.render(message,True,(255,255,0)),(200,500))

            screen.blit(font.render("Unsafe",True,(255,255,255)),(200,420))
            screen.blit(font.render("Safe",True,(255,255,255)),(500,420))

            for event in pygame.event.get():

                if event.type == pygame.MOUSEBUTTONDOWN:

                    if btn1.collidepoint(event.pos):
                        if q["correct"]=="unsafe":
                            correct.play()
                            score+=10
                            message="Correct!"
                            pygame.time.delay(800)
                            answered=True
                        else:
                            wrong.play()
                            message="Wrong! "+q["tip"]

                    if btn2.collidepoint(event.pos):
                        if q["correct"]=="safe":
                            correct.play()
                            score+=10
                            message="Correct!"
                            pygame.time.delay(800)
                            answered=True
                        else:
                            wrong.play()
                            message="Wrong! "+q["tip"]

            pygame.display.update()

    return score