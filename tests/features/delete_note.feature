Feature: Delete note

  Scenario: Delete note with valid id
    Given a note exists
    When I send DELETE /notes/{id}
    Then status code is 200
    And note is gone

  Scenario: Delete note with invalid id
    Given note id "999" does not exist
    When I send DELETE /notes/{id}
    Then status code is 404