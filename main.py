from fastapi import FastAPI, Request, Form
from fastapi.responses import HTMLResponse

app = FastAPI()

@app.get("/", response_class=HTMLResponse)
def form():
    return """
    <html>
        <head>
            <title>Multiplication Table</title>
        </head>
        <body>
            <h2>Enter a number to get its multiplication table</h2>
            <form method="post">
                <input type="number" name="number" required>
                <button type="submit">Get Table</button>
            </form>
        </body>
    </html>
    """

@app.post("/", response_class=HTMLResponse)
async def show_table(number: int = Form(...)):
    table_html = f"<h2>Multiplication Table of {number}</h2><ul>"
    for i in range(1, 11):
        table_html += f"<li>{number} × {i} = {number * i}</li>"
    table_html += "</ul><a href='/'>Back</a>"
    
    return f"""
    <html>
        <head>
            <title>Result</title>
        </head>
        <body>
            {table_html}
        </body>
    </html>
    """
