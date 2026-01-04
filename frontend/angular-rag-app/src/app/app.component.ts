import { Component } from '@angular/core';
import { RagService } from './rag.service';

@Component({
  selector: 'app-root',
  templateUrl: './app.component.html',
  styleUrls: ['./app.component.css']
})
export class AppComponent {

  pdfFile: any;
  csvFile: any;

  siteUrl: string = "";
  question: string = "";
  answer: string = "";

  sources: string[] = [];

  constructor(private rag: RagService) {}

  onPDFSelect(event: any){
    this.pdfFile = event.target.files[0];
  }

  onCSVSelect(event: any){
    this.csvFile = event.target.files[0];
  }

  uploadPDF(){
    this.rag.uploadPDF(this.pdfFile).subscribe(res => {
      alert("PDF uploaded and ingested successfully");
    });
  }

  uploadCSV(){
    this.rag.uploadCSV(this.csvFile).subscribe(res => {
      alert("CSV uploaded and ingested successfully");
    });
  }

  uploadWebsite(){
    this.rag.uploadWebsite(this.siteUrl).subscribe(res => {
      alert("Website ingested successfully");
    });
  }

  askQuestion(){
    this.rag.askQuestion(this.question).subscribe((res: any) => {
      this.answer = res.answer;
      this.sources = res.sources;
    });
  }
}
