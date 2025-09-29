from src.slide_generator import generate_slides

def test_generate_slides():
    lines = ["Title: Test Presentation", "Section: Point1, Point2"]
    prs = generate_slides(lines)
    assert prs.slides
    assert len(prs.slides) == 2
