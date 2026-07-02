def generate_css(theme):
    css = ":root {\n"

    for role, color in theme.items():
        css += f" --color - {role} : {color};\n"

    css += "}"
    return css    
