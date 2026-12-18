#!/usr/bin/env python3

from pathlib import Path
import argparse
import os
import sys
import csv
from datetime import datetime, timedelta
from icalendar import Calendar, Event

def parse_args():
    parser = argparse.ArgumentParser(description='Convert Auriga CSV to iCalendar format.')
    parser.add_argument('-i', '--input_file', help='Path to the input CSV file', required=True)
    parser.add_argument('-o', '--output_file', help='Path to the output iCalendar file', default='auriga.ics', required=False)
    return parser.parse_args()

def parse_csv(csvfile):
    """
    Header for Supaéro is :
    Début	Fin	Type d'activité	UPs	Intervenants	Groupes	Salles	Description	Statut d'intervention
    """
    # We need to pick the 2nd row as header and 4th row onward as data.
    # Data is well suited for Dicts so DictReader is a good choice.
    csv_stripped = [line for line in csvfile if line.strip()]  # Skip empty lines
    csv_uncommented = csv_stripped[1:2] + csv_stripped[3:]  # Skip the first line (header) and the third line (empty)
    reader = csv.DictReader(csv_uncommented, delimiter=';')
    for row in reader:
        yield parse_event(row)
    
def parse_event(row):
    """
    Parse a single row from the CSV and return an iCalendar Event object.
    Timezones should be Paris.
    """
    event = Event()
    event.add('uid', f"{row['Début']}-{row['Fin']}-{row['Type d\'activité']}-{row['UPs']}-{row['Intervenants']}-{row['Groupes']}-{row['Salles']}")
    event.add('dtstamp', datetime.now())
    event.add('dtstart', datetime.strptime(row['Début'], '%d/%m/%Y - %H:%M'))
    event.add('dtend', datetime.strptime(row['Fin'], '%d/%m/%Y - %H:%M'))
    event.add('summary', f"{row['Type d\'activité']} - {row['UPs']} - {row['Groupes']}")
    event.add('description', "\n".join([f"Type: {row['Type d\'activité']}", f"Matière: {row['UPs']}", f"Intervenants: {row['Intervenants']}", f"Groupes: {row['Groupes']}", f"Salles: {row['Salles']}", f"Description: {row['Description']}", f"Statut d'intervention: {row['Statut d\'intervention']}"]))
    return event

def make_calendar(courses):
    """
    Create an iCalendar object from a list of courses (events).
    """
    cal = Calendar()
    cal.add('prodid', '-//Auriga to iCalendar Converter//mxm.dk//')
    cal.add('version', '2.0')
    
    for course in courses:
        cal.add_component(course)
    
    return cal

def main(args):
    """
    Main function to convert Auriga CSV to iCalendar format.
    """
    out_Path = Path(args.output_file)
    if not out_Path.parent.exists():
        os.makedirs(out_Path.parent, exist_ok=True)
    
    with open(args.input_file, 'r', encoding='utf-8') as csvfile:
        courses = parse_csv(csvfile)
        cal = make_calendar(courses)
    
    with open(out_Path, 'wb') as icsfile:
        icsfile.write(cal.to_ical())

if __name__ == '__main__':
    args = parse_args()
    main(args)