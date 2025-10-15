from random import randint
import movie_storage_sql
import os


# UTILITIES


def get_movies():
    """Fetches the current, fresh list of movies from the LOCAL database."""
    return movie_storage_sql.list_movies()


# Pause
def pause_program():
    input("""
Press Enter to continue...
""")
    menu_interface()


# FEATURES


# 0. Exit
def exit_movies():
    print("""
Goodbye Looser!""")


# 1. List movies
def list_movies():
    movies = get_movies()
    print(f"""
{len(movies)} movies in total:
""")
    for title, details in movies.items():
        print(f"{title} ({details['year']}): {details['rating']}")
    pause_program()


# 2. Add movie
def add_movie():
    movie_name = input("Enter the full name of the movie you'd like to add: ")
    movie_storage_sql.add_movie(movie_name)
    pause_program()


# 3. Delete movie
def delete_movie():
    movies = get_movies()
    movie_name = input("Enter the full name of the movie you'd like to delete: ")
    if movie_name in movies:
        movie_storage_sql.delete_movie(movie_name)
        print(f"'{movie_name}' is deleted.")
        pause_program()
    else:
        print(f"{movie_name} is not in the list.")
        pause_program()


# 4. Update movie
def update_movie():
    movies = get_movies()
    movie_name = input("Enter the full name of a movie you'd like to update: ")
    if movie_name in movies:
        new_rating = float(input("Enter a new rating (0-10): "))
        new_year = int(input("Enter the year: "))
        movie_storage_sql.update_movie(movie_name, new_year, new_rating)
        print(f"'{movie_name}' updated.")
        pause_program()
    else:
        print(f"{movie_name} is not in the list.")
        pause_program()


# 5. Stats
def stats():
    movies = get_movies()
    ratings = []
    sorted_movies = sorted(movies.items(), key=lambda x: x[1]['rating'], reverse=True)
    for title, details in sorted_movies:
        ratings.append(details['rating'])

    # Average
    average_rating = f"{(sum(ratings) / len(ratings)):.1f}"

    # Median
    if len(ratings) == 0:
        median_rating = 0.0
    elif len(ratings) % 2 == 1:
        median_rating = ratings[len(ratings) // 2]
    else:
        middle_value_1 = ratings[len(ratings) // 2 - 1]
        middle_value_2 = ratings[len(ratings) // 2]
        median_rating = (middle_value_1 + middle_value_2) / 2

    # Best
    top_movies = []
    top_rating = sorted_movies[0][1]['rating']
    for title, details in sorted_movies:
        if details['rating'] == top_rating:
            top_movies.append(f"{title}: {details['rating']}")
    best_movies = ", ".join(top_movies)

    # Worst
    bottom_movies = []
    bottom_rating = sorted_movies[-1][1]['rating']
    for title, details in sorted_movies:
        if details['rating'] == bottom_rating:
            bottom_movies.append(f"{title}: {details['rating']}")
    worst_movies = ", ".join(bottom_movies)

    print("""
Movies stats:
          """)
    print(f"Average rating: {average_rating}")
    print(f"Median rating:  {median_rating}")
    print(f"Best movie(s): {best_movies}")
    print(f"Worst movie(s): {worst_movies}")
    pause_program()


# 6. Random movie
def random_movie():
    movies = get_movies()
    movies_list = list(movies.keys())
    random_index = randint(0, len(movies_list) - 1)
    random_title = movies_list[random_index]
    print(f"Your movie for tonight: {random_title}, it's rated {movies[random_title]['rating']}.")
    pause_program()


# 7. Search movie
def search_movie():
    movies = get_movies()
    query = input("Enter part of movie name: ").lower()
    movies_found = 0
    print("""
Search results:
                    """)
    for title, details in movies.items():
        if query in title.lower():
            movies_found += 1
            print(f"{title}, {details['rating']}")

    if movies_found == 0:
        print(f"Nothing found on '{query}'")
    pause_program()


# 8. Movies sorted by rating
def movies_sorted():
    movies = get_movies()
    sorted_movies = sorted(movies.items(), key=lambda item: item[1]['rating'], reverse=True)
    print("""
    Movies sorted by rating:
    """)
    for title, details in sorted_movies:
        print(f"{title}: {details['rating']}")
    pause_program()


# 9. Generate website

# Read html template file
def load_html(file_path):
    """Loads a HTML file"""
    with open(file_path, 'r') as dataobj:
        html: str = dataobj.read()
        return html

# Create HTML-markup string
#html_string = "Hello World"
def create_html_string():
    movies = get_movies()
    output = ''
    for title, details in movies.items():
        poster = movie_storage_sql.get_poster(title)
        output += f'<li>\n'
        output += f'    <div class="movie">\n'
        output += f'        <img class="movie-poster" src="{poster}">\n'
        output += f'        <div class="movie-title">{title}</div>\n'
        output += f'        <div class="movie-year">{details["year"]}</div>\n'
        output += f'    </div>\n'
        output += f'</li>\n'
    return output

# Write html result file
def create_html(file_path, data):
    """Creates a new html file from a data"""
    # Get the directory where this script is located
    script_dir = os.path.dirname(os.path.abspath(__file__))
    # Create file in the same directory as the script
    full_path = os.path.join(script_dir, file_path)
    with open(file_path, 'w') as fileobj:
        fileobj.write(data)
    print(f"""
File created at: {os.path.abspath(file_path)}""")

# Generate website
def generate_website(template_file_path, output_file_path):
    # Load template
    template = load_html(template_file_path)
    # Create HTML markup for cards
    data = create_html_string()
    # Paste cards into the template
    new_html = template.replace('__TEMPLATE_MOVIE_GRID__', data)
    # Write the template with cards to the new file
    create_html(output_file_path, new_html)
    pause_program()



# PROGRAM


# Menu text
menu = """********** My Movies Database **********

Menu:
0. Exit
1. List movies
2. Add movie
3. Delete movie
4. Update movie
5. Stats
6. Random movie
7. Search movie
8. Movies sorted by rating
9. Generate website
10. Filter movies
"""


# Menu interface
def menu_interface():
    while True:
        print(menu)
        choice = input("Enter choice (1-10): ")

        if choice == "0": #exit
            exit_movies()
            break
        elif choice == "1":  #list
            list_movies()
        elif choice == "2":  #add
            add_movie()
        elif choice == "3":  #delete
            delete_movie()
        elif choice == "4":  #update
            update_movie()
        elif choice == "5":  #stats
            stats()
        elif choice == "6":  #random
            random_movie()
        elif choice == "7":  #search
            search_movie()
        elif choice == "8":  #sorted by rating
            movies_sorted()
        elif choice == "9":  #sorted by year
            generate_website('_static/index_template.html', '_static/index.html')
        elif choice == "10":  #filter
            pass
        else:
            print("""
Invalid choice.

        """)


def main():
    menu_interface()


if __name__ == "__main__":
    main()