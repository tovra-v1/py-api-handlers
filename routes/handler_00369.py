from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/xpathi-00/Handler00369', methods=['GET'])
	def Handler00369_get():
		return Handler00369_post()

	@app.route('/api/xpathi-00/Handler00369', methods=['POST'])
	def Handler00369_post():
		RESPONSE = ""

		param = ""
		for name in request.form.keys():
			if "Handler00369" in request.form.getlist(name):
				param = name
				break

		import configparser
		
		bar = 'safe!'
		conf5527 = configparser.ConfigParser()
		conf5527.add_section('section5527')
		conf5527.set('section5527', 'keyA-5527', 'a_Value')
		conf5527.set('section5527', 'keyB-5527', param)
		bar = conf5527.get('section5527', 'keyA-5527')

		import elementpath
		import xml.etree.ElementTree as ET
		import helpers.utils

		try:
			root = ET.parse(f'{helpers.utils.RES_DIR}/employees.xml')
			query = f"/Employees/Employee[@emplid=\'{bar}\']"
			nodes = elementpath.select(root, query)
			node_strings = []
			for node in nodes:
				node_strings.append(' '.join([e.text for e in node]))

			RESPONSE += (
				f'Your XPATH query results are: <br>[ {', '.join(node_strings)} ]'
			)
		except:
			RESPONSE += (
				f'Error parsing XPath Query: \'{escape_for_html(query)}\''
			)

		return RESPONSE

