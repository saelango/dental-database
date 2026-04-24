#! /usr/bin/env python

import psycopg2, sys, datetime

# usage()
# Print error messages to stderr
def usage():
    print("Usage:  python3 runElectionsApplication.py userid pwd", file=sys.stderr)
    sys.exit(-1)
# end usage

# The three Python functions that for Lab4 should appear below.
# Write those functions, as described in Lab4 Section 4 (and Section 5,
# which describes the Stored Function used by the third Python function).
#
# Write the tests of those function in main, as described in Section 6
# of Lab4.


 # countNumberOfPatients (myConn, theDentistID):
 # The visits table tells us about visits made by a patient (patientID) to a dentist (dentistID).
 #
 # Besides the database connection, the countNumberOfPatients function has one parameter, an
 # integer, theDentistID.
 #
 # countNumberOfPatients counts the number of different patients that the dentis dentistID has,
 # based onthe number of different patient values that appears in the visits table.
 #
 # countNumberOfPatients returns that value.
 #
 # For more details, including error handling and return codes, see the Lab4 pdf.

def countNumberOfPatients (myConn, theDentistID):

    # Python function to be supplied by students

    # MY CODE START

    try:
        myCursor = myConn.cursor()
        # checking if dentist exists
        sql1 = "SELECT COUNT(*) FROM Dentists WHERE dentistID = %s"
        myCursor.execute(sql1, (theDentistID,))
        row1 = myCursor.fetchone()
        # if dentist doesn't exist
        if row1[0] == 0:
            myCursor.close()
            return -1
        
        # getting the distinct patients from dentist
        sql = "SELECT COUNT(DISTINCT patientID) FROM Visits WHERE dentistID = %s"
        myCursor.execute(sql, (theDentistID,))
        row = myCursor.fetchone()
        myCursor.close()
        return row[0] # returns the distinct number of patients for the specified dentist
    except:
        myCursor.close()
        return -1 # errors lead to a return of -1

    # MY CODE END

# end printNumPartyCandidatesAndOfficeHolders


# emphasizeToothSide (myConn, toothSide):
# In the Teeth table, the value of quadrant has been 'TR', 'BR', 'TL', or 'BL', indicating respectively a top right tooth, a bottom right
# tooth, a top left, and a bottom left tooth.
#
# Besides the database connection, emphasizeToothSide has another parameter, toothSide, which is a single character.
# If toothSize is 'L', then mphasizeToothSide should put 'LEFT ' in front of the toothName of the left teeth.
# If toothSize is 'R', then mphasizeToothSide should put 'RIGHT ' in front of the toothName of the right teeth.
# Other values of toothSize are errors.
#
# emphasizeToothSide should return the number of teeth whose toothName values were updated.
#
# For more details, including error handling, see the Lab4 pdf.

def emphasizeToothSide (myConn, toothSide):
    
    # Python function to be supplied by students
    # You'll need to figure out value to return.

    # MY CODE START

    try:
        myCursor = myConn.cursor()

        # other values that are not L and R are errors, so returning -1
        if toothSide not in ['L', 'R']:
            return -1

        # updating left teeth
        if toothSide == 'L':
            sql = "UPDATE Teeth SET toothName = 'LEFT' || toothName WHERE quadrant IN ('TL', 'BL')"
        # updating right teeth
        elif toothSide == 'R':
            sql = "UPDATE Teeth SET toothName = 'RIGHT' || toothName WHERE quadrant IN ('TR', 'BR')"
        
        myCursor.execute(sql)
        myCursor.close()
        
        return myCursor.rowcount
    except:
        myCursor.close()
        return -1 # errors lead to a return of -1

    # MY CODE END

# end emphasizeToothSide


# cancelSomeVisits (myConn, maxVisitCancellations :
# Besides the database connection, this Python function has one other parameter,
# maxVisitCancellations, which is an integer.
#
# cancelSomeVisits invokes a Stored Function, cancelSomeVisitsFunction, that you will need to
# implement and store in the database according to the description in Section 5.  The Stored
# Function cancelSomeVisitsFunction has all the same parameters as cancelSomeVisits (except
# for the database connection, which is not a parameter for the Stored Function), and it returns
# an integer.
#
# Section 5 of the Lab4 tells you which visits to cancel and explains the integer value
# that cancelSomeVisitsFunction returns.  The cancelSomeVisits Python function returns the
# the same integer value that the cancelSomeVisitsFunction Stored Function returns.
#
# cancelSomeVisitsFunction doesn’t print anything.  The cancelSomeVisits function must only
# invoke the Stored Function cancelSomeVisitsFunction, which does all of the work for this part
# of the assignment; cancelSomeVisits should not do any of the work itself.
#
# For more details, see the Lab4 pdf.

def cancelSomeVisits (myConn, maxVisitCancellations):

# We're giving you the code for cancelSomeVisits, but you'll have to write the
# Stored Function cancelSomeVisitsFunction yourselves in a PL/pgSQL file named
# cancelSomeVisitsFunctionFunction.pgsql
        
    try:
        myCursor = myConn.cursor()
        sql = "SELECT cancelSomeVisitsFunction(%s)"
        myCursor.execute(sql, (maxVisitCancellations, ))
    except:
        print("Call of cancelSomeVisitsFunction with argument", maxVisitCancellations, "had error", file=sys.stderr)
        myCursor.close()
        myConn.close()
        sys.exit(-1)
    
    row = myCursor.fetchone()
    myCursor.close()
    return(row[0])

#end cancelSomeVisits


def main():

    if len(sys.argv)!=3:
       usage()

    hostname = "cse182-db.lt.ucsc.edu"
    userID = sys.argv[1]
    pwd = sys.argv[2]

    # Try to make a connection to the database
    try:
        myConn = psycopg2.connect(host=hostname, user=userID, password=pwd)
    except:
        print("Connection to database failed", file=sys.stderr)
        sys.exit(-1)
        
    # We're making every SQL statement a transaction that commits.
    # Don't need to explicitly begin a transaction.
    # Could have multiple statement in a transaction, using myConn.commit when we want to commit.
    
    myConn.autocommit = True
    
    # There are other correct ways of writing all of these calls correctly in Python.
        
    # Perform tests of countNumberOfPatients, as described in Section 6 of Lab4.
    # Print their outputs (including error outputs) here, not in countNumberOfPatients.
    # You may use a Python method to help you do the printing.


    # MY CODE START

    # testing as mentioned in lab pdf
    dentistids = [11, 17, 44, 66]

    # testing each dentist id in list
    for dentistID in dentistids:
        outcome = countNumberOfPatients(myConn, dentistID)
        if outcome >= 0:
            print(f"Number of patients for dentist {dentistID} is {outcome} patients\n")
        else:
            print(f"The dentist with dentistID {dentistID} does not exist.\n")
    # MY CODE END



    # Perform tests of emphasizeToothSide, as described in Section 6 of Lab4.
    # Print their outputs (including error outputs) here, not in emphasizeToothSide.
    # You may use a Python method to help you do the printing.
 

    # MY CODE START
    # testing as mentioned in lab pdf
    toothsides = ['L', 'R', 'C']

    # testing each tooth side in list
    for i in toothsides:
        outcome = emphasizeToothSide(myConn, i)
        if outcome >= 0:
            print(f"Number of teeth whose toothName values for {i} were updated by {outcome}\n")
        else:
            print(f"Tooth side can only be L or R\n")
    # MY CODE END

 
    # Perform tests of cancelSomeVisits, as described in Section 6 of Lab4,
    # Print their outputs (including error outputs) here, not in cancelSomeVisits.
    # You may use a Python method to help you do the printing.
  
    # MY CODE START
    # testing as mentioned in lab pdf
    cancellations = [2, 4, 3, 1]
    # testing each tooth side in list
    for i in cancellations:
        outcome = cancelSomeVisits(myConn, i)
        if outcome >= 0:
            print(f"Number of visits cancelled for maxVisitsCancellations value {i} is {outcome}\n")
        else:
            print(f"Error: Cancelation for maxVisitCancellations value {i} failed or another error occurred.\n")
    # MY CODE END
  
    myConn.close()
    sys.exit(0)
#end

#------------------------------------------------------------------------------
if __name__=='__main__':

    main()

# end
