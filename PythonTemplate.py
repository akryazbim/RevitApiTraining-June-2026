# ==========================
# IMPORTS
# ==========================

import clr
import sys

sys.path.append(r'C:\Program Files (x86)\IronPython 2.7\Lib')

from System import*
from System.Collections.Generic import *

clr.AddReference('ProtoGeometry')
from Autodesk.DesignScript.Geometry import *

clr.AddReference("RevitNodes")
import Revit
clr.ImportExtensions(Revit.Elements)
clr.ImportExtensions(Revit.GeometryConversion)
clr.AddReference("RevitServices")
import RevitServices
from RevitServices.Persistence import DocumentManager 
from RevitServices.Transactions import TransactionManager 

clr.AddReference("RevitAPI")
clr.AddReference("RevitAPIUI")

import Autodesk 
from Autodesk.Revit.DB import *
from Autodesk.Revit.DB.Mechanical import *
from Autodesk.Revit.DB.Electrical import *
from Autodesk.Revit.DB.Plumbing import *

from Autodesk.Revit.UI import *

# ==========================
# DOCUMENTS
# ==========================

doc = DocumentManager.Instance.CurrentDBDocument
uiapp = DocumentManager.Instance.CurrentUIApplication 
app = uiapp.Application 
uidoc = uiapp.ActiveUIDocument

def tolist(obj1):
    if isinstance(obj1,(list, tuple, set)): return obj1
    else: return [obj1]
# ==========================
# INPUTS
# ==========================

element = UnwrapElement(IN[0])

# ==========================
# CODE
# ==========================

TransactionManager.Instance.EnsureInTransaction(doc)



TransactionManager.Instance.TransactionTaskDone()
# ==========================
# OUTPUT
# ==========================
OUT = element