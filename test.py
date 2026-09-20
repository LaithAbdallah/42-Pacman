import pygame

pygame.init()
screen = pygame.display.set_mode((640, 480))
clock = pygame.time.Clock()
font = pygame.font.SysFont(None, 32)

# Input variables
user_text = ""
input_rect = pygame.Rect(200, 200, 240, 40)
color_active = pygame.Color("dodgerblue2")
color_inactive = pygame.Color("lightskyblue3")
color = color_inactive
active = False

# Enable text input events explicitly
pygame.key.start_text_input()

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
            
        # Toggle activation on mouse click
        if event.type == pygame.MOUSEBUTTONDOWN:
            if input_rect.collidepoint(event.pos):
                active = True
                color = color_active
            else:
                active = False
                color = color_inactive

        # Handle keyboard actions when active
        if active:
            if event.type == pygame.TEXTINPUT:
                user_text += event.text  # Append the typed text
                
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_BACKSPACE:
                    user_text = user_text[:-1]  # Delete the last character
                elif event.key == pygame.K_RETURN:
                    print(f"Submitted text: {user_text}")
                    user_text = ""  # Reset after enter

    screen.fill((30, 30, 30))

    # Render text surface
    text_surface = font.render(user_text, True, (255, 255, 255))
    
    # Dynamically expand the box width if text overflows
    input_rect.w = max(240, text_surface.get_width() + 10)
    
    # Draw input box background, borders, and text
    pygame.draw.rect(screen, color, input_rect, 2)
    screen.blit(text_surface, (input_rect.x + 5, input_rect.y + 8))

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
