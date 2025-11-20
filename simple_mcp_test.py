#!/usr/bin/env python3
"""
Simple MCP test for files-db-mcp
"""
import sys
import json

def main():
    try:
        while True:
            line = sys.stdin.readline()
            if not line:
                break
                
            try:
                message = json.loads(line.strip())
                
                if message.get("method") == "initialize":
                    # Send initialize response
                    response = {
                        "jsonrpc": "2.0",
                        "id": message.get("id"),
                        "result": {
                            "protocolVersion": "2024-11-05",
                            "capabilities": {
                                "tools": {}
                            },
                            "serverInfo": {
                                "name": "files-db-mcp",
                                "version": "0.1.0"
                            }
                        }
                    }
                    print(json.dumps(response), flush=True)
                    
                elif message.get("method") == "tools/list":
                    tools_response = {
                        "jsonrpc": "2.0",
                        "id": message.get("id"),
                        "result": {
                            "tools": [
                                {
                                    "name": "search_files",
                                    "description": "Search for files using vector similarity",
                                    "inputSchema": {
                                        "type": "object",
                                        "properties": {
                                            "query": {
                                                "type": "string",
                                                "description": "Search query"
                                            }
                                        },
                                        "required": ["query"]
                                    }
                                },
                                {
                                    "name": "get_file_content",
                                    "description": "Get content of a specific file",
                                    "inputSchema": {
                                        "type": "object",
                                        "properties": {
                                            "file_path": {
                                                "type": "string",
                                                "description": "Path to the file"
                                            }
                                        },
                                        "required": ["file_path"]
                                    }
                                }
                            ]
                        }
                    }
                    print(json.dumps(tools_response), flush=True)
                    
            except json.JSONDecodeError:
                continue
                
    except KeyboardInterrupt:
        pass
    except Exception:
        pass

if __name__ == "__main__":
    main()