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
                pp_words[word_indices] = '\n'
                continue
            else:
                pp_words[word_indices] = str_word
                continue
        
        keyword_indices = {}
        # Check for keywords in policy.
        for word_splice_indices, word in pp_words.items():
            if word.upper() in self.keywords:
                # It's a keyword.
                keyword_indices[word_splice_indices] = word.upper()
            else:
                continue
        
        # After finding keywords then find the interesting sections
        # based on the concentration of keywords in the policy.
        print(keyword_indices)  # Print the keyword indicies - TEMPORARY
        if keyword_indices:
            last_word_splice_indices = list(keyword_indices.keys())[0]
            index_margin_of_error = 20
            interesting_sections = []
            start_word_splice_indices = 0
            end_word_splice_indices = 0
            set_section_word = False
            is_first_iteration = True
            count_section = 0
            section_size_limit = 10
            last_section_extra_chars = 0
            last_period_index = 0
            for word_splice_indices in keyword_indices.keys():
                if is_first_iteration:
                    is_first_iteration = False
                    continue
                
                # Check if the keywords are close enough to form an "interesting" section.
                kw_difference = word_splice_indices[0] - last_word_splice_indices[0]
                if kw_difference <= index_margin_of_error:
                    count_section += 1
                    if set_section_word == False:
                        start_word_splice_indices = last_word_splice_indices
                        set_section_word = True
                elif kw_difference > index_margin_of_error * 1.5: # The keywords are not close enough - minimize section size.
                    count_section += 2
                
                # Make a section if section size limit is reached.
                if count_section >= section_size_limit:
                    end_word_splice_indices = last_word_splice_indices

                    start_of_section = last_period_index
                    end_of_section = end_word_splice_indices[1]
                    # Find the sections by the indices of the first and last relevant section words.
                    section = self.policy[start_of_section:end_of_section+1]
                    # Add everything after the "relevant" section up to a period.
                    last_section_extra_chars = 0
                    for char in self.policy[end_of_section:]:
                        last_section_extra_chars += 1
                        if char == '.':
                            # Found period.
                            last_period_index = end_of_section + last_section_extra_chars+1

                            section += char
                            break
                        else:
                            section += char
                    
                    # Append the final section to the array.
                    interesting_sections.append(section)

                    # Reset variables.
                    count_section = 0
                    set_section_word = False
                
                last_word_splice_indices = word_splice_indices
            
            # FOR NOW, just print the found sections in the terminal.
            for section in interesting_sections:
                print(section + "\nNEW:\n")
            
            return interesting_sections
        else:
            return []