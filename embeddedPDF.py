import pikepdf 

pdf = pikepdf.new()

# JavaScript code
embedded_code = "app.alert('Hello, World!');"

# JavaScript action dictionary
js_action = pdf.make_indirect({
    "/S": pikepdf.Name("/JavaScript"),
    "/JS": embedded_code
})

# Set JavaScript to run when document opens
pdf.Root.OpenAction = js_action

# Save result
pdf.save("hello.pdf")