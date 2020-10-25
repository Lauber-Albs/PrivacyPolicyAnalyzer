import os
from math import ceil

from .utils import splitWithIndices


class Analyzer():
    """The analyzer that will be analyzing and parsing the policy."""

    def __init__(self, policy):
        """Initialization."""
        self.policy = policy
        self.keywords = []
        self.interesting_sections = {}
        self.section_importance_rates = [30, 25]
        self.prepare_keywords()
    

    def prepare_keywords(self):
        """Prepare the keywords for use."""
        keywords = open("analyzer/keywords.txt", "r").read().split("\n")
        self.keywords = keywords


    def organize_sections(self):
        """
            Organize the interesting sections after finding them.
            Will return nothing if no sections have been created yet.
            :return: critical_sections, worrying_sections, other_sections
        """
        if self.interesting_sections:
            critical_sections = {}
            worrying_sections = {}
            other_sections = {}
            for importance, section in self.interesting_sections.items():
                new_importance = ceil(importance / (len(section) / 2000))
                importance = importance if new_importance < importance else new_importance
                if importance > self.section_importance_rates[0]:
                    critical_sections[section[30:]] = section
                elif importance > self.section_importance_rates[1]:
                    worrying_sections[section[30:]] = section
                else:
                    other_sections[section[30:]] = section
            
            print("CRIT: " + str(critical_sections) + " WORRY: " + str(worrying_sections) + " OTHER: " + str(other_sections))
            return critical_sections, worrying_sections, other_sections
        else:
            return {}, {}, {}
    
    def find_interesting_sections(self):
        """
            Find the interesting sections based on the amount of keywords 
            and how close they are together.
        """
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
        if keyword_indices:
            last_word_splice_indices = list(keyword_indices.keys())[0]
            if len(self.policy) > 150000:
                index_margin_of_error = 30
            elif len(self.policy) > 70000:
                index_margin_of_error = 35
            elif len(self.policy) > 30000:
                index_margin_of_error = 40
            elif len(self.policy) > 10000:
                index_margin_of_error = 45
            else:
                index_margin_of_error = 50
            failure_count = 0
            interesting_sections = {}
            start_word_splice_indices = 0
            end_word_splice_indices = 0
            set_section_word = False
            is_first_iteration = True
            discard_section = False
            count_section = 0
            section_size_limit = 8
            last_section_extra_chars = 0
            last_period_index = 0
            kw_counter = 0
            for word_splice_indices in keyword_indices.keys():
                kw_counter += 1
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
                elif kw_difference > index_margin_of_error and set_section_word == True: # The keywords are not close enough.
                    failure_count += 1

                if failure_count >= section_size_limit:
                    # Discard section - Not "interesting" enough.
                    discard_section = True
                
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
                    if not discard_section and len(section) >= 150:
                        interesting_sections[kw_counter] = section

                    # Reset variables.
                    count_section = 0
                    failure_count = 0
                    kw_counter = 0
                    discard_section = False
                    set_section_word = False
                
                last_word_splice_indices = word_splice_indices

            self.interesting_sections = interesting_sections
