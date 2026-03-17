"""Pydantic models for API request/response validation."""

from typing import Literal

from pydantic import BaseModel, Field
from pydantic_settings import SettingsConfigDict


class EmployeeRecord(BaseModel):
    """Employee data model for attrition prediction.

    Attributes:
        satisfaction_employee_environnement: Satisfaction with work environment (1-4)
        satisfaction_employee_nature_travail: Satisfaction with nature of work (1-4)
        satisfaction_employee_equipe: Satisfaction with team (1-4)
        satisfaction_employee_equilibre_pro_perso: Work-life balance satisfaction (1-4)
        note_evaluation_precedente: Previous evaluation score (1-4)
        note_evaluation_actuelle: Current evaluation score (3-4)
        niveau_hierarchique_poste: Hierarchical level (1-5)
        niveau_education: Education level (1-5)
        heure_supplementaires: Overtime hours (0/1)
        a_quitte_l_entreprise: Has left company (0/1)
        augementation_salaire_precedente: Previous salary increase (11-25)
        age: Employee age
        revenu_mensuel: Monthly revenue
        nombre_experiences_precedentes: Number of previous experiences
        annee_experience_totale: Total years of experience
        annees_dans_l_entreprise: Years in the company
        annees_dans_le_poste_actuel: Years in current position
        annees_depuis_la_derniere_promotion: Years since last promotion
        annes_sous_responsable_actuel: Years under current manager
        nombre_participation_pee: PEE participation count
        nb_formations_suivies: Number of trainings completed
        distance_domicile_travail: Commute distance
        genre: Gender (F/M)
        statut_marital: Marital status
        departement: Department
        poste: Job position
        domaine_etude: Field of study
        frequence_deplacement: Travel frequency
    """

    model_config = SettingsConfigDict(extra="allow")

    satisfaction_employee_environnement: Literal[1, 2, 3, 4]
    satisfaction_employee_nature_travail: Literal[1, 2, 3, 4]
    satisfaction_employee_equipe: Literal[1, 2, 3, 4]
    satisfaction_employee_equilibre_pro_perso: Literal[1, 2, 3, 4]

    note_evaluation_precedente: Literal[1, 2, 3, 4]
    note_evaluation_actuelle: Literal[3, 4]

    niveau_hierarchique_poste: Literal["1", "2", "3", "4", "5"]

    niveau_education: Literal[1, 2, 3, 4, 5]

    heure_supplementaires: Literal[0, 1]
    a_quitte_l_entreprise: Literal[0, 1]

    augementation_salaire_precedente: int = Field(ge=11, le=25)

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
