from typing import Literal

from pydantic import BaseModel, Field
from pydantic_settings import SettingsConfigDict


class EmployeeRecord(BaseModel):
    model_config = SettingsConfigDict(extra="allow")

    # Satisfaction scores (1-4)
    satisfaction_employee_environnement: Literal[1, 2, 3, 4]
    satisfaction_employee_nature_travail: Literal[1, 2, 3, 4]
    satisfaction_employee_equipe: Literal[1, 2, 3, 4]
    satisfaction_employee_equilibre_pro_perso: Literal[1, 2, 3, 4]

    # Evaluation notes
    note_evaluation_precedente: Literal[1, 2, 3, 4]
    note_evaluation_actuelle: Literal[3, 4]

    # Hierarchical level (stored as string in source data)
    niveau_hierarchique_poste: Literal["1", "2", "3", "4", "5"]

    # Education level
    niveau_education: Literal[1, 2, 3, 4, 5]

    # Boolean-like fields (0/1)
    heure_supplementaires: Literal[0, 1]
    a_quitte_l_entreprise: Literal[0, 1]

    # Salary increase: 11–25
    augementation_salaire_precedente: int = Field(ge=11, le=25)

    # Positive numeric fields
    age: int = Field(gt=0)
    revenu_mensuel: int = Field(gt=0)
    nombre_experiences_precedentes: int = Field(ge=0)
    annee_experience_totale: int = Field(ge=0)
    annees_dans_l_entreprise: int = Field(ge=0)
    annees_dans_le_poste_actuel: int = Field(ge=0)
    annees_depuis_la_derniere_promotion: int = Field(ge=0)
    annes_sous_responsable_actuel: int = Field(ge=0)
    nombre_participation_pee: int = Field(ge=0)
    nb_formations_suivies: int = Field(ge=0)
    distance_domicile_travail: int = Field(gt=0)

    # Categorical fields
    genre: Literal["F", "M"]
    statut_marital: Literal["Célibataire", "Marié(e)", "Divorcé(e)"]
    departement: Literal["Commercial", "Consulting", "RH"]
    poste: Literal[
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
    domaine_etude: Literal[
        "Infra & Cloud",
        "Autre",
        "Transformation Digitale",
        "Marketing",
        "Entrepreunariat",
        "RH-etudes",
    ]
    frequence_deplacement: Literal["Occasionnel", "Frequent", "Aucun"]
