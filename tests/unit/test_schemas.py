"""
Tests for EmployeeRecord Pydantic validation schema.
Run from app/ with: pytest test_schema.py -v
"""

import pytest
from pydantic import ValidationError

from app.schema import EmployeeRecord

# ---------------------------------------------------------------------------
# Fixtures
# ---------------------------------------------------------------------------


@pytest.fixture
def valid_payload():
    """A fully valid employee record to use as a base for all tests."""
    return {
        "satisfaction_employee_environnement": 2,
        "note_evaluation_precedente": 3,
        "niveau_hierarchique_poste": "2",
        "satisfaction_employee_nature_travail": 4,
        "satisfaction_employee_equipe": 1,
        "satisfaction_employee_equilibre_pro_perso": 3,
        "note_evaluation_actuelle": 3,
        "heure_supplementaires": 1,
        "augementation_salaire_precedente": 15,
        "age": 34,
        "genre": "F",
        "revenu_mensuel": 5993,
        "statut_marital": "Marié(e)",
        "departement": "Commercial",
        "poste": "Manager",
        "nombre_experiences_precedentes": 4,
        "annee_experience_totale": 10,
        "annees_dans_l_entreprise": 6,
        "annees_dans_le_poste_actuel": 4,
        "a_quitte_l_entreprise": 0,
        "nombre_participation_pee": 1,
        "nb_formations_suivies": 3,
        "distance_domicile_travail": 8,
        "niveau_education": 3,
        "domaine_etude": "Marketing",
        "frequence_deplacement": "Occasionnel",
        "annees_depuis_la_derniere_promotion": 2,
        "annes_sous_responsable_actuel": 5,
    }


# @pytest.fixture
# def valid_payload():
#     """A fully valid employee record to use as a base for all tests."""
#     return {
#         "id_employee": 1,
#         "age": 41,
#         "genre": "F",
#         "revenu_mensuel": 5993,
#         "statut_marital": "Célibataire",
#         "departement": "Commercial",
#         "poste": "Cadre Commercial",
#         "nombre_experiences_precedentes": 8,
#         "annee_experience_totale": 8,
#         "annees_dans_l_entreprise": 6,
#         "annees_dans_le_poste_actuel": 4,
#         "a_quitte_l_entreprise": 1,
#         "nombre_participation_pee": 0,
#         "nb_formations_suivies": 0,
#         "distance_domicile_travail": 1,
#         "niveau_education": 2,
#         "domaine_etude": "Infra & Cloud",
#         "frequence_deplacement": "Occasionnel",
#         "annees_depuis_la_derniere_promotion": 0,
#         "annes_sous_responsable_actuel": 5,
#         "satisfaction_employee_environnement": 2,
#         "note_evaluation_precedente": 3,
#         "niveau_hierarchique_poste": "2",
#         "satisfaction_employee_nature_travail": 4,
#         "satisfaction_employee_equipe": 1,
#         "satisfaction_employee_equilibre_pro_perso": 1,
#         "note_evaluation_actuelle": 3,
#         "heure_supplementaires": 1,
#         "augementation_salaire_precedente": 11,
#     }


def make_record(valid_payload, **overrides):
    """Helper: clone valid_payload and apply field overrides."""
    return {**valid_payload, **overrides}


# ---------------------------------------------------------------------------
# Happy path
# ---------------------------------------------------------------------------


class TestValidPayload:
    def test_full_valid_record(self, valid_payload):
        record = EmployeeRecord(**valid_payload)
        assert record.age == 34

    def test_all_satisfaction_values(self, valid_payload):
        for v in [1, 2, 3, 4]:
            record = EmployeeRecord(
                **make_record(valid_payload, satisfaction_employee_environnement=v)
            )
            assert record.satisfaction_employee_environnement == v

    def test_all_genre_values(self, valid_payload):
        for g in ["F", "M"]:
            record = EmployeeRecord(**make_record(valid_payload, genre=g))
            assert record.genre == g

    def test_all_frequence_deplacement_values(self, valid_payload):
        for f in ["Occasionnel", "Frequent", "Aucun"]:
            record = EmployeeRecord(
                **make_record(valid_payload, frequence_deplacement=f)
            )
            assert record.frequence_deplacement == f

    def test_all_statut_marital_values(self, valid_payload):
        for s in ["Célibataire", "Marié(e)", "Divorcé(e)"]:
            record = EmployeeRecord(**make_record(valid_payload, statut_marital=s))
            assert record.statut_marital == s

    def test_all_departement_values(self, valid_payload):
        for d in ["Commercial", "Consulting", "RH"]:
            record = EmployeeRecord(**make_record(valid_payload, departement=d))
            assert record.departement == d

    def test_all_postes(self, valid_payload):
        postes = [
            "Cadre Commercial",
            "Assistant de Direction",
            "Consultant",
            "Tech Lead",
            "Manager",
            "Senior Manager",
            "Représentant Commercial",
            "Directeur Technique",
            "Ressources Humaines",
        ]
        for p in postes:
            record = EmployeeRecord(**make_record(valid_payload, poste=p))
            assert record.poste == p

    def test_all_domaine_etude_values(self, valid_payload):
        domaines = [
            "Infra & Cloud",
            "Autre",
            "Transformation Digitale",
            "Marketing",
            "Entrepreunariat",
            "RH-etudes",
        ]
        for d in domaines:
            record = EmployeeRecord(**make_record(valid_payload, domaine_etude=d))
            assert record.domaine_etude == d

    def test_all_niveau_hierarchique_values(self, valid_payload):
        for n in ["1", "2", "3", "4", "5"]:
            record = EmployeeRecord(
                **make_record(valid_payload, niveau_hierarchique_poste=n)
            )
            assert record.niveau_hierarchique_poste == n

    def test_augmentation_salaire_boundaries(self, valid_payload):
        record_min = EmployeeRecord(
            **make_record(valid_payload, augementation_salaire_precedente=11)
        )
        record_max = EmployeeRecord(
            **make_record(valid_payload, augementation_salaire_precedente=25)
        )
        assert record_min.augementation_salaire_precedente == 11
        assert record_max.augementation_salaire_precedente == 25

    def test_zero_allowed_for_experience_fields(self, valid_payload):
        record = EmployeeRecord(
            **make_record(
                valid_payload,
                nombre_experiences_precedentes=0,
                annee_experience_totale=0,
                annees_dans_l_entreprise=0,
                annees_dans_le_poste_actuel=0,
                annees_depuis_la_derniere_promotion=0,
                annes_sous_responsable_actuel=0,
                nombre_participation_pee=0,
                nb_formations_suivies=0,
            )
        )
        assert record.annee_experience_totale == 0


# ---------------------------------------------------------------------------
# Literal fields — invalid values
# ---------------------------------------------------------------------------


class TestLiteralFieldsRejected:

    @pytest.mark.parametrize(
        "field,bad_value",
        [
            ("satisfaction_employee_environnement", 5),
            ("satisfaction_employee_environnement", 0),
            ("satisfaction_employee_nature_travail", 5),
            ("satisfaction_employee_equipe", 0),
            ("satisfaction_employee_equilibre_pro_perso", 99),
            ("note_evaluation_precedente", 5),
            ("note_evaluation_precedente", 0),
            ("note_evaluation_actuelle", 1),  # only 3 and 4 are valid
            ("note_evaluation_actuelle", 2),
            ("note_evaluation_actuelle", 5),
            ("niveau_hierarchique_poste", "0"),
            ("niveau_hierarchique_poste", "6"),
            ("niveau_hierarchique_poste", 2),  # int instead of str
            ("niveau_education", 0),
            ("niveau_education", 6),
            ("heure_supplementaires", 2),
            ("heure_supplementaires", -1),
            ("a_quitte_l_entreprise", 2),
            ("a_quitte_l_entreprise", -1),
            ("genre", "X"),
            ("genre", "f"),  # case-sensitive
            ("statut_marital", "Veuf"),
            ("departement", "Finance"),
            ("poste", "Stagiaire"),
            ("domaine_etude", "Droit"),
            ("frequence_deplacement", "Jamais"),
            ("frequence_deplacement", "frequent"),  # case-sensitive
        ],
    )
    def test_invalid_literal(self, valid_payload, field, bad_value):
        with pytest.raises(ValidationError):
            EmployeeRecord(**make_record(valid_payload, **{field: bad_value}))


# ---------------------------------------------------------------------------
# Numeric range validation
# ---------------------------------------------------------------------------


class TestNumericRanges:

    @pytest.mark.parametrize(
        "field,bad_value",
        [
            ("age", 0),
            ("age", -1),
            ("revenu_mensuel", 0),
            ("revenu_mensuel", -500),
            ("distance_domicile_travail", 0),
            ("distance_domicile_travail", -1),
            ("nombre_experiences_precedentes", -1),
            ("annee_experience_totale", -1),
            ("annees_dans_l_entreprise", -1),
            ("annees_dans_le_poste_actuel", -1),
            ("annees_depuis_la_derniere_promotion", -1),
            ("annes_sous_responsable_actuel", -1),
            ("nombre_participation_pee", -1),
            ("nb_formations_suivies", -1),
            ("augementation_salaire_precedente", 10),  # below min
            ("augementation_salaire_precedente", 26),  # above max
            ("augementation_salaire_precedente", -5),
        ],
    )
    def test_out_of_range(self, valid_payload, field, bad_value):
        with pytest.raises(ValidationError):
            EmployeeRecord(**make_record(valid_payload, **{field: bad_value}))

    @pytest.mark.parametrize(
        "field",
        [
            "age",
            "revenu_mensuel",
            "distance_domicile_travail",
            "nombre_experiences_precedentes",
            "annee_experience_totale",
        ],
    )
    def test_positive_values_accepted(self, valid_payload, field):
        record = EmployeeRecord(**make_record(valid_payload, **{field: 1}))
        assert getattr(record, field) == 1


# ---------------------------------------------------------------------------
# Missing fields
# ---------------------------------------------------------------------------


class TestMissingFields:

    @pytest.mark.parametrize(
        "field",
        [
            "satisfaction_employee_environnement",
            "age",
            "genre",
            "poste",
            "revenu_mensuel",
            "a_quitte_l_entreprise",
        ],
    )
    def test_missing_required_field(self, valid_payload, field):
        payload = {k: v for k, v in valid_payload.items() if k != field}
        with pytest.raises(ValidationError):
            EmployeeRecord(**payload)


# ---------------------------------------------------------------------------
# Type coercion edge cases
# ---------------------------------------------------------------------------


class TestTypeEdgeCases:

    def test_string_instead_of_int_for_satisfaction(self, valid_payload):
        with pytest.raises(ValidationError):
            EmployeeRecord(
                **make_record(valid_payload, satisfaction_employee_environnement="2")
            )  # str not accepted

    def test_float_instead_of_int_for_age(self, valid_payload):
        # Pydantic v2 will coerce 34.0 → 34 by default; document this behaviour
        record = EmployeeRecord(**make_record(valid_payload, age=34.0))
        assert record.age == 34

    def test_none_rejected_for_required_field(self, valid_payload):
        with pytest.raises(ValidationError):
            EmployeeRecord(**make_record(valid_payload, genre=None))
