from nicegui import ui
with ui.header() as head:
    ui.label("My Website")
inp = ui.input('input here')
ui.button("Click it", on_click= lambda : [
    ui.notify(f'You entered {inp.value}')
])
with ui.footer() as gooy:
    ui.label('My best')
ui.colors(primary='#00ff00')
ui.run(native=True)