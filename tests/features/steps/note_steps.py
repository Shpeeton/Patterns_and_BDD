from behave import given, when, then
from tests.note_page import NotePage
from tests.note_factory import NoteFactory

@given('I have valid note data')
def step_valid_data(context):
    context.data = NoteFactory.valid_note()

@given('I have invalid note data')
def step_invalid_data(context):
    context.data = NoteFactory.invalid_note()

@given('no notes exist')
def step_no_notes(context):
    page = NotePage()
    for note in page.get_all().json():
        page.delete(note['id'])

@given('notes exist')
def step_notes_exist(context):
    page = NotePage()
    page.create(NoteFactory.valid_note())
    page.create(NoteFactory.valid_note())

@given('a note exists')
def step_note_exists(context):
    page = NotePage()
    context.note = NoteFactory.valid_note()
    resp = page.create(context.note)
    context.note_id = resp.json()['id']

@given('note id "{id}" does not exist')
def step_id_not_exist(context, id):
    context.note_id = id

@given('I have update data')
def step_update_data(context):
    context.data = NoteFactory.update_data()


@when('I send POST /notes')
def step_post_notes(context):
    context.resp = NotePage().create(context.data)

@when('I send GET /notes')
def step_get_notes(context):
    context.resp = NotePage().get_all()

@when('I send GET /notes/{id}')
def step_get_note(context, id):
    note_id = id if hasattr(context, 'note_id') is False else context.note_id
    context.resp = NotePage().get_one(note_id)

@when('I send PUT /notes/{id}')
def step_put_note(context, id):
    note_id = id if hasattr(context, 'note_id') is False else context.note_id
    context.resp = NotePage().update(note_id, context.data)

@when('I send DELETE /notes/{id}')
def step_delete_note(context, id):
    note_id = id if hasattr(context, 'note_id') is False else context.note_id
    context.resp = NotePage().delete(note_id)
    context.deleted_id = note_id

@then('status code is {code:d}')
def step_status_code(context, code):
    assert context.resp.status_code == code, \
        f"Expected {code}, got {context.resp.status_code}"

@then('response has id and correct data')
def step_check_create(context):
    data = context.resp.json()
    assert data['title'] == context.data['title']
    assert data['content'] == context.data['content']
    assert 'id' in data

@then('response is empty list')
def step_empty_list(context):
    assert context.resp.json() == []

@then('response is not empty')
def step_not_empty(context):
    assert len(context.resp.json()) > 0

@then('response has correct note data')
def step_check_get_one(context):
    data = context.resp.json()
    assert data['title'] == context.note['title']
    assert data['content'] == context.note['content']

@then('response has updated data')
def step_check_update(context):
    data = context.resp.json()
    assert data['title'] == context.data['title']
    assert data['content'] == context.data['content']

@then('note is gone')
def step_check_delete(context):
    resp = NotePage().get_one(context.deleted_id)
    assert resp.status_code == 404