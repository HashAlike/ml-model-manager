def create_config(    
        
    name: str,
    description: str,
    parameters: dict, 

    ) -> dict:



    if (not isinstance(name, str)) or (not isinstance(description, str)) or (not isinstance(parameters, dict)):
        raise TypeError("Geçersiz Türde Girdi!")

    name= name.strip()
    description= description.strip()
    

    if (name== "") or (description==""):
        raise ValueError("Boş girdi!")



    return {

        "name": name,
        "description": description,
        "parameters": parameters

    }

