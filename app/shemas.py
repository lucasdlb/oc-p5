from pydantic import BaseModel


class PredictionInput(BaseModel):
    heure_supplementaires: int
    # satisfaction_employee_environnement: float
    # note_evaluation_precedente: float
    # niveau_hierarchique_poste: str
    # satisfaction_employee_nature_travail: float
    # satisfaction_employee_equipe: float
    # satisfaction_employee_equilibre_pro_perso: float
    # note_evaluation_actuelle: float
    # augementation_salaire_precedente: float
    # age: int
    # genre: str
    # revenu_mensuel: float
    # statut_marital: str
    # departement: str
    # poste: str
    # nombre_experiences_precedentes: int
    # annee_experience_totale: float
    # annees_dans_l_entreprise: float
    # annees_dans_le_poste_actuel: float
    # nombre_participation_pee: int
    # nb_formations_suivies: int
    # distance_domicile_travail: float
    # niveau_education: str
    # domaine_etude: str
    # frequence_deplacement: str
    # annees_depuis_la_derniere_promotion: float
    # annes_sous_responsable_actuel: float
