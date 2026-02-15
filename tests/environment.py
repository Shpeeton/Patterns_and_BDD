from tests.note_page import NotePage

def before_scenario(context, scenario):
    context.page = NotePage()
    context.factory = __import__('note_factory').NoteFactory