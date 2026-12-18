from env._base import BaseEnv


class Env(BaseEnv):
    pct_admin_code: str = "PCT-ADMIN-LOCAL"
    pct_solve_vision_model: str = "pixtral-large-latest"
    pct_solve_text_model: str = "mistral-large-latest"
    pct_ocr_model: str = "mistral-ocr-latest"


env = Env()
