def evaluate(data):
    if not isinstance(data,dict) or set(data) != {'height', 'rectangles', 'width'}: raise ValueError("fields")
    rectangles = data['rectangles']
    width = data['width']
    height = data['height']
    return {'outside':[i for i,(x,y,w,h) in enumerate(rectangles) if min(x,y,w,h)<0 or x+w>width or y+h>height]}
