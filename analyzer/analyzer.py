import os

from .utils import splitWithIndices

class Analyzer():
    """The analyzer that will be analyzing and parsing the policy."""

    def __init__(self, policy):
        """Initialization."""
        self.policy = policy
        self.keywords = []
        self.prepare_keywords()
    
    def prepare_keywords(self):
        """Prepare the keywords for use."""
        keywords = open("analyzer/keywords.txt", "r").read().split("\n")
        self.keywords = keywords

    def find_interesting_sections(self):
        """Find the interesting sections based on the amount of keywords."""
        # Split the policy up before checking.
        pp_words = {}
        for word_indices in list(splitWithIndices(self.policy)):
            str_word = self.policy[word_indices[0]:word_indices[1]]
            if str_word == '':
                pp_words[word_indices[0]] = '\n'
                continue
            else:
                pp_words[word_indices[0]] = str_word
                continue
        
        keyword_indices = {}
        # Check for keywords in policy.
        for index, word in pp_words.items():
            if word.upper() in self.keywords:
                # It's a keyword.
                keyword_indices[index] = word.upper()
            else:
                continue
        
        # After finding keywords then find the interesting sections
        # based on the concentration of keywords in the policy.
        print(keyword_indices)  # Print the keyword indicies - TEMPORARY
        if keyword_indices:
            last_index = list(keyword_indices.keys())[0]
            index_margin_of_error = 80
            interesting_sections = []
            start_word_index = 0
            end_word_index = 0
            set_section_word = False
            is_first_iteration = True
            count_section = 0
            section_size_limit = 3
            last_section_extra_chars = 0
            last_period_index = 0
            for index in keyword_indices.keys():
                if is_first_iteration:
                    is_first_iteration = False
                    continue
                
                # Make a section if section size limit is reached.
                if count_section >= section_size_limit:
                    end_word_index = last_index

                    start_of_section = start_word_index - (start_word_index - last_period_index)
                    
                    end_of_section = end_word_index + (self.policy.find(" ", end_word_index) - end_word_index)
                    # Find the sections by the indices of the first and last relevant section words.
                    section = self.policy[start_of_section:end_of_section+1]
                    # Add everything after the "relevant" section up to a period.
                    last_section_extra_chars = 0
                    count = 0
                    for i, char in enumerate(self.policy[end_word_index+(self.policy.find(" ", end_word_index) - end_word_index):]):
                        last_section_extra_chars += 1
                        count += 1
                        if char == '.':
                            # Found period.
                            last_period_index = (end_word_index+(self.policy.find(" ", end_word_index) - end_word_index)) + count

                            section += char
                            break
                        else:
                            section += char
                    
                    # Append the final section to the array.
                    interesting_sections.append(section)

                    # Reset variables.
                    count_section = 0
                    set_section_word = False
                
                # Check if the keywords are close enough to form an "interesting" section.
                if index - last_index <= index_margin_of_error:
                    count_section += 1
                    if set_section_word == False:
                        start_word_index = last_index
                        set_section_word = True
                
                # Newlines can indicate sections - accelerate section.
                if keyword_indices[index] == '\n' and count_section != 0:
                    count_section += 1
                
                last_index = index
            
            # FOR NOW, just print the found sections in the terminal.
            for section in interesting_sections:
                print(section + "\nNEW:\n")
            
            return interesting_sections
        else:
            return []