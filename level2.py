import pygame

def run_level2(screen):

    pygame.mixer.init()

    correct = pygame.mixer.Sound("assets/sounds/correct.wav")
    wrong = pygame.mixer.Sound("assets/sounds/wrong.wav")

    font = pygame.font.SysFont(None,35)

    questions = [
        {"text":"Download cracked software.exe","correct":"cancel","tip":"Cracked files contain malware"},
        {"text":"Teacher sent PDF","correct":"open","tip":"Trusted source"},
        {"text":"Unknown plugin install","correct":"cancel","tip":"Never install unknown plugins"}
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

            open_btn = pygame.Rect(150,400,200,60)
            cancel = pygame.Rect(450,400,200,60)

            pygame.draw.rect(screen,(200,0,0),open_btn)
            pygame.draw.rect(screen,(0,200,0),cancel)

            screen.blit(font.render(q["text"],True,(255,255,255)),(100,200))
            screen.blit(font.render(f"Time: {time_left}",True,(255,255,0)),(600,20))
            screen.blit(font.render(message,True,(255,255,0)),(200,500))

            screen.blit(font.render("Open",True,(255,255,255)),(220,420))
            screen.blit(font.render("Cancel",True,(255,255,255)),(480,420))

            for event in pygame.event.get():

                if event.type == pygame.MOUSEBUTTONDOWN:

                    if open_btn.collidepoint(event.pos):
                        if q["correct"]=="open":
                            correct.play()
                            score+=10
                            message="Correct!"
                            pygame.time.delay(800)
                            answered=True
                        else:
                            wrong.play()
                            message="Wrong! " + q["tip"]

                    if cancel.collidepoint(event.pos):
                        if q["correct"]=="cancel":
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