# Gender Stereotypes Within Animated Movies

## Overview:

The dataset I created contains 50 rows from 10 movies with 5 scenes each specifically targeting gender stereotypes and discrimination in animated movies. I also audit an existing movie dialogue dataset to compare my custom dataset I created.

## Files

- `data/movies-data.csv` contains the original 50 scene records I craeted.
- `data/scene-labels-to-complete.csv` contains the scene interpretation labels.
- `data/movies-data-final.csv` the finalized and combined original records with the interpretation labels.
- `data/all_movies_emotions.csv` is the existing dialogue dataset I used to create the audit.
- `code/initial-dataset.py` creates the original scene dataset.
- `notebooks/audited_dataset_scenes.ipynb` creates and checks the custom dataset and audits the dialogue dataset through a jupyter notebook.

## My Custom Dataset

The ten films are I selected were *Mulan* (1998), *The Nightmare Before Christmas* (1993), *Frozen* (2013), *Shrek* (2001), *Aladdin* (1992), *Beauty and the Beast* (1991), *Brave* (2012), *Tangled* (2010), *The Princess and the Frog* (2009), and *Cinderella* (1950). I selected films I had already watched before and scenes that seemed the most relevant to the topic such as marriage, authority, work, beauty, and women’s independence.

Each row represents one scene and the columns include scene ID, film title and year, timestamp, scene description, proposed stereotype, discriminatory action, and evidence. The final dataset also has three additional interpretation fields from merging data:

- `character_response` This shows whether the character accepts, resists, has a mixed response, or has an unclear response to the stereotype shown in the data.
- `narrative_treatment` This shows whether the scene or story appears to either endorse, criticize, complicate, or leave the stereotype unresolved.

- `interpretive_confidence` This shows my confidence level in the interpretation as either high, medium, or low.

The original `reinforces_or_challenges` field is still there however from the first version of the dataset. The new fields just separate the character’s response from how the story demonstrates the stereotype.

Through this data, it cannot show how often stereotypes appear throughout every animated movie or movie that is similar to this. Scene descriptions and evidence are interpreted through me, and timestamps should be double checked in case of there may be wrong timestaps for some scenes.


## Existing Dataset Audit

The dialogue dataset I audited is from the [Gender Equality in Movies project](https://github.com/melihkurtaran/DIE_Gender_Equality_in_Movies) that was already created. This CSV includes things such as character dialogue, gender labels, movie titles, years, and a list of their emotion scores. Within the jupyter notebook, it dives into the size of the CSV file, missing or blank values, gender label counts, rows with zero values across emotion columns, and movie titles and years. While there are rows with zero emotion scores. This does not prove that the character contains no emotion. 


## How to Run my Code:

Open `notebooks/audited_dataset_scenes.ipynb` in Jupyter or VS Code and run the cells from top to bottom. The notebook uses Python and pandas. If pandas is not installed, install it with:

```bash
pip install pandas
```

