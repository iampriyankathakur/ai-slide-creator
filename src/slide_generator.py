from pptx import Presentation

def generate_slides(text_lines):
    prs = Presentation()
    
    for line in text_lines:
        if line.strip():
            if line.lower().startswith("title:"):
                slide = prs.slides.add_slide(prs.slide_layouts[0])
                slide.shapes.title.text = line.replace("Title:", "").strip()
            else:
                slide = prs.slides.add_slide(prs.slide_layouts[1])
                slide.shapes.title.text = line.split(":")[0].strip()
                body = slide.shapes.placeholders[1]
                bullet_points = [point.strip() for point in line.split(":")[1].split(",")]
                for point in bullet_points:
                    p = body.text_frame.add_paragraph()
                    p.text = point
    return prs
